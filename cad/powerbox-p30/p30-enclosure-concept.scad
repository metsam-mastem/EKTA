// EKTA PowerBox P30 — parametric mechanical concept
// Status: PROPOSED / NOT RELEASED FOR FABRICATION.
// Units: millimetres. This model is an envelope study, not a verified fit model.

$fn = 48;

// Measured internal food-container dimensions supplied by user:
tub_inner_x = 300;
tub_inner_y = 220;
tub_inner_z = 70;

// Proposed removable electronics tray:
tray_x = 286;
tray_y = 206;
tray_t = 3;
wall_t = 3;
wall_h = 30;

// Proposed battery base envelope ONLY; must be revised to match actual outer tub
// dimensions and the selected commercial battery cartridge.
battery_base_x = 310;
battery_base_y = 230;
battery_base_z = 110;
base_wall = 3;
base_floor = 4;

// Placeholder cartridge clearance envelope, not a battery specification.
cartridge_x = 190;
cartridge_y = 175;
cartridge_z = 85;

show_tub_reference = true;
show_electronics_tray = true;
show_battery_base = true;
show_placeholder_cartridge = true;

module rounded_box(x,y,z,r=8) {
    // Minkowski-based rounded block; subtract small corner radius from dimensions.
    minkowski() {
        cube([x-2*r,y-2*r,z-2*r], center=false);
        cylinder(r=r,h=0.01);
    }
}

module tray() {
    color([0.15,0.22,0.28,0.9]) {
        cube([tray_x,tray_y,tray_t]);
        translate([0,0,tray_t]) cube([tray_x,wall_t,wall_h]);
        translate([0,tray_y-wall_t,tray_t]) cube([tray_x,wall_t,wall_h]);
        translate([0,wall_t,tray_t]) cube([wall_t,tray_y-2*wall_t,wall_h]);
        translate([tray_x-wall_t,wall_t,tray_t]) cube([wall_t,tray_y-2*wall_t,wall_h]);
    }
}

module battery_base() {
    color([0.08,0.10,0.13,0.95])
    difference() {
        cube([battery_base_x,battery_base_y,battery_base_z]);
        translate([base_wall,base_wall,base_floor])
            cube([battery_base_x-2*base_wall,battery_base_y-2*base_wall,battery_base_z]);
    }
}

module placeholder_cartridge() {
    color([0.1,0.35,0.68,0.8])
        translate([(battery_base_x-cartridge_x)/2,
                   (battery_base_y-cartridge_y)/2,
                   base_floor+5])
            cube([cartridge_x,cartridge_y,cartridge_z]);
}

if (show_tub_reference)
    color([0.65,0.78,0.86,0.15])
        translate([0,0,0]) cube([tub_inner_x,tub_inner_y,tub_inner_z]);

if (show_electronics_tray)
    translate([(tub_inner_x-tray_x)/2,(tub_inner_y-tray_y)/2,2])
        tray();

if (show_battery_base)
    translate([tub_inner_x+35,0,0])
        battery_base();

if (show_placeholder_cartridge)
    translate([tub_inner_x+35,0,0])
        placeholder_cartridge();

// Known limitation: this is an envelope model only. It does not model lid clips,
// hinges, corner radii, external tub geometry, connector cutouts, ventilation,
// tolerances, material strength, battery restraints or thermal clearances.
