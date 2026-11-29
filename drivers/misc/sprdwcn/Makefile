subdir-ccflags-y := \
	-I$(srctree)/$(src)/include \
	-I$(srctree)/$(src)/boot \
	-I$(srctree)/$(src)/platform \
	-I$(srctree)/$(src)/platform/rf \
	-Wno-error

obj-$(CONFIG_SC23XX) += wcn_bus.o
obj-$(CONFIG_WCN_SIPC) += sipc/
obj-$(CONFIG_WCN_BOOT) += platform/
obj-$(CONFIG_SC2342_INTEG) += boot/
obj-$(CONFIG_WCN_PLATFORM) += platform/
