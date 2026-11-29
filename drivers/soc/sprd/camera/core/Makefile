ccflags-y += -I$(srctree)/$(src)/../common \
             -I$(srctree)/$(src)/../interface \
             -I$(srctree)/$(src)/../sensor \
             -I$(srctree)/$(src)/../sensor/csi2/sprd/r2p0 \
             -I$(srctree)/$(src)/../flash/flash_drv \
             -I$(srctree)/$(src)/dcam_r6p0_isp_r6p91/inc \
             -I$(srctree)/$(src)/dcam_r6p0_isp_r6p91/common \
             -I$(srctree)/drivers/staging/android/ion
sprd_camera-y := $(patsubst $(srctree)/$(src)/%.c,%.o,$(shell find $(srctree)/$(src)/dcam_r6p0_isp_r6p91 -name "*.c"))
obj-$(CONFIG_SPRD_CAMERA_CORE_DCAM_R6P0) += sprd_camera.o
