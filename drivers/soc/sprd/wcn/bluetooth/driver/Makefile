ccflags-y += -DDEBUG
sprdbt_tty-y := $(patsubst $(srctree)/$(src)/%.c,%.o,$(wildcard $(srctree)/$(src)/tty-sipc/*.c $(srctree)/$(src)/tty-sipc/alignment/*.c))
obj-$(CONFIG_SPRD_WCN_BT_SIPC) += sprdbt_tty.o
