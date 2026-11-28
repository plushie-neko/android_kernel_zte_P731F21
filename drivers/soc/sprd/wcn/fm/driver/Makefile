ccflags-y += -DDEBUG
sprd_fm-y := $(patsubst $(srctree)/$(src)/%.c,%.o,$(wildcard $(srctree)/$(src)/fm_sipc/*.c))
obj-$(CONFIG_SPRD_WCN_FM_SIPC) += sprd_fm.o
