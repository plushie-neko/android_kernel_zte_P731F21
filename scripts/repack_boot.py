#!/usr/bin/env python3
"""
Repack an Android Boot Image v2 (ZTE Blade L9 / P731F21) with a new uncompressed ARM32 kernel Image,
preserving the exact stock ramdisk, DT table (dtb.img), offsets, cmdline, and os_version.
"""
import hashlib
import struct
import sys

def align(val: int, page: int) -> int:
    return (val + page - 1) & ~(page - 1)

def pad(data: bytes, page: int) -> bytes:
    rem = len(data) % page
    return data if rem == 0 else data + b"\x00" * (page - rem)

def main():
    if len(sys.argv) != 4:
        print(f"Usage: {sys.argv[0]} <stock_boot.img> <new_Image> <output_boot.img>")
        sys.exit(1)

    stock = open(sys.argv[1], "rb").read()
    new_kernel = open(sys.argv[2], "rb").read()

    magic, ksz, kaddr, rsz, raddr, ssz, saddr, tags, pgsz, hdr_ver, os_ver = struct.unpack_from("<8sIIIIIIIIII", stock, 0)
    assert magic == b"ANDROID!", f"Bad boot magic: {magic!r}"
    assert hdr_ver == 2, f"Expected boot header v2, got v{hdr_ver}"
    rec_sz, rec_off, hdr_sz, dtb_sz, dtb_addr = struct.unpack_from("<IQIIQ", stock, 1632)

    koff = pgsz
    roff = koff + align(ksz, pgsz)
    soff = roff + align(rsz, pgsz)
    rcoff = soff + align(ssz, pgsz)
    doff = rcoff + align(rec_sz, pgsz)

    ramdisk = stock[roff:roff + rsz]
    second = stock[soff:soff + ssz]
    rec_dtbo = stock[rcoff:rcoff + rec_sz]
    dtb = stock[doff:doff + dtb_sz]

    hdr = bytearray(stock[:pgsz])
    struct.pack_into("<I", hdr, 8, len(new_kernel))

    # Recompute Android boot image SHA-1 ID field (offset 576, 32 bytes)
    h = hashlib.sha1()
    for blob in (new_kernel, ramdisk, second, rec_dtbo, dtb):
        h.update(blob)
        h.update(struct.pack("<I", len(blob)))
    digest = h.digest() + b"\x00" * 12
    hdr[576:608] = digest

    out = bytearray()
    out.extend(hdr)
    out.extend(pad(new_kernel, pgsz))
    out.extend(pad(ramdisk, pgsz))
    if second:
        out.extend(pad(second, pgsz))
    if rec_dtbo:
        out.extend(pad(rec_dtbo, pgsz))
    if dtb:
        out.extend(pad(dtb, pgsz))

    max_sz = 36700160  # 35 MiB boot_a/boot_b partition
    assert len(out) <= max_sz, f"Repacked boot.img ({len(out)} B) exceeds 35 MiB ({max_sz} B)!"

    open(sys.argv[3], "wb").write(out)
    print(f"Repacked {sys.argv[3]}: {len(out)} bytes (kernel: {ksz} -> {len(new_kernel)}, ramdisk: {rsz}, dtb: {dtb_sz})")

if __name__ == "__main__":
    main()
