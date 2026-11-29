// SPDX-License-Identifier: GPL-2.0
/*
 * Spreadtrum / Unisoc SC7731E (pike2) DT machine definition.
 */
#include <asm/mach/arch.h>

static const char *const sprd_dt_compat[] __initconst = {
	"sprd,sc7731e",
	"sprd,sp7731e",
	NULL
};

DT_MACHINE_START(SPRD_DT, "Spreadtrum SC7731E (Flattened Device Tree)")
	.dt_compat	= sprd_dt_compat,
MACHINE_END
