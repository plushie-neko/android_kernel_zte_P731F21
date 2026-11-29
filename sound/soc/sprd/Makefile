ccflags-y += -I$(srctree)/sound/soc/sprd/codec/sprd/
subdir-ccflags-y += -I$(srctree)/sound/soc/sprd/include/

obj-$(CONFIG_SND_SOC_SPRD) += sprd-asoc-common.o sprd-asoc-card-utils.o \
                              sprd-asoc-card-utils-legacy.o \
                              sprd-asoc-card-utils-hook.o
obj-$(CONFIG_SND_SOC_SPRD) += platform/
obj-$(CONFIG_SND_SOC_SPRD) += codec/dummy-codec/
obj-$(CONFIG_SND_SOC_SPRD_VBC_R1P0V3) += dai/vbc/r1p0v3/
obj-$(CONFIG_SND_SOC_SPRD_VAUDIO) += dai/vaudio/
obj-$(CONFIG_SND_SOC_SPRD_I2S) += dai/i2s/
obj-$(CONFIG_SND_SOC_SPRD_CODEC_SC2721) += codec/sprd/sc2721/
obj-$(CONFIG_SND_SOC_SPRD_R1P0V3_SC2721) += vbc-rxpx-codec-sc27xx.o
snd-soc-i2s-dummy-objs := i2s-r0p0-dummy-codec.o
obj-$(CONFIG_SND_SOC_SPRD_I2S_DUMMY) += snd-soc-i2s-dummy.o
