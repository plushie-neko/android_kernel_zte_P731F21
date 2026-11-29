ccflags-y += -DDEBUG
sprdwl_ng-y := $(patsubst $(srctree)/$(src)/%.c,%.o,$(shell find $(srctree)/$(src)/sc2332 -name "*.c"))
obj-$(CONFIG_SPRD_WCN_WLAN_SC2332) += sprdwl_ng.o
