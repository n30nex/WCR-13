// WCR-13  A4   |   Mechanical fit model in mm
// Use mode="assembly", "tray", "cover" or "cradle". Parts export in print orientation.
// Origin at the PCB corner next to X1. Y increases toward X2. View from +Z.
// Confirm stack heights, antenna clearances and tolerances before printing.
mode="assembly";
$fn=44;
w=202;
h=160;
base=2.6;
boss=6;
pcb=1.6;
free=34;
roof=2.4;
floorZ=base+boss;
faceZ=floorZ+pcb;
roofZ=faceZ+free;
edgeX=3.5;
edgeY=11;
mount=3.5;
// Optional removable strap tray. Measure the unit before printing.
showCradle=false;
unit=[88,56];
play=.6;
rail=1.8;
slot=12;
dock=[142,80];
cx=unit[0]+2*play;
cy=unit[1]+2*play+2*rail;
module cradle(){
    assert(cx<90 && cy<65,"Check clearance to the J3 opening, switch and vents before enlarging");
    difference(){
        union(){
            translate([-cx/2,-cy/2,0])cube([cx,cy,2.4]);
            for (side=[-1,1]) translate([0,side*(cy-rail)/2,5.5])
                cube([cx-6,rail,6.4],center=true);
        }
        // Slots through base, beside each rail. Route straps below the tray.
        for(x=[-cx*.27,cx*.27])for(side=[-1,1])
            translate([x,side*(cy/2-rail-2.0),1.2])cube([slot,2.6,5],center=true);
        translate([0,0,1]) cube([cx*.28,cy*.6,5],center=true);
    }
}
// Change only after measuring the seated SDR and its plug centre.
sdrX=81.65;
sdrY=81.5;
opening=[24,38];
body=[18,30,80];
module corners() {
    for (x=[5,w-5]) for(y=[5,h-5]) translate([x,y,0]) children();
}
module plate(zr){
    hull() for(x=[-edgeX+5,w+edgeX-5]) for(y=[-edgeY+5,h+edgeY-5])
        translate([x,y,0]) cylinder(r=5,h=zr);
}
module vents(row,depth,n,width){
    for(i=[0:n-1]) hull() for(y=[row,row+depth])
        translate([21+i*width,y,-1]) cylinder(d=4.5,h=6);
}
module tray(){
    difference(){
        union(){
            plate(base);
            corners() translate([0,0,base-0.1]) cylinder(d=7,h=boss+0.1);
            for(y=[-edgeY,h+edgeY-2]) translate([2,y,base-0.1]) cube([w-4,2,boss+1.7]);
        }
        corners() translate([0,0,-1]) cylinder(d=mount,h=15);
        for(y=[17,68,119]) vents(y,24,21,8);
    }
}
// This surface lies on the print bed. The roof faces upwards once installed.
module cover(){
    difference(){
        union(){
            plate(roof);
            corners() translate([0,0,roof-.1]) cylinder(d=7,h=free+.1);
            for(y=[-edgeY+0.2,h+edgeY-2.2]) translate([2,y,roof-.1]) cube([w-4,2,free-1]);
            for(y=[-edgeY+2,h+edgeY-8])for(x=[-edgeX,w+edgeX-2])
                translate([x,y,roof-.1]) cube([2,6,free-1]);
        }
        corners() translate([0,0,-1]) cylinder(d=mount,h=free+roof+2);
        translate([sdrX-opening[0]/2,sdrY-opening[1]/2,-1]) cube([opening[0],opening[1],roof+2]);
        // Top actuator on SW1. Right side left open.
        translate([188,84,-1])cube([20,16,roof+2]);
        for(y=[8,49,91,132]) for(i=[0:23]){
            x=21+i*7;
            if((x<184 || y!=91) && (y+20<sdrY-opening[1]/2-5 || y>sdrY+opening[1]/2+5 || abs(x-sdrX)>opening[0]/2+5))
                hull() for(yy=[y,y+20]) translate([x,yy,-1]) cylinder(d=4.5,h=6);
        }
    }
}
module component(x,y,z,dx,dy,dz,tint){
    color(tint) translate([x-dx/2,y-dy/2,z])cube([dx,dy,dz]);
}
module board(){
    color("#18544c") translate([0,0,floorZ]) difference(){
        cube([w,h,pcb]);
        corners() translate([0,0,-1]) cylinder(d=3.2,h=4);
    }
    for(i=[0:4]) for(side=[0,1]){
        x=36+i*34;
        y=side==0?21.25:h-21.25;
        s=side==0?1:-1;
        for(k=[-1,1]) component(x+k*11.43,y,faceZ,2.54,40.64,8.5,"#151d24");
        component(x,y+6.175*s,faceZ+8.5,25.4,53.6,1.6,"#192530");
        component(x,y-17.375*s,faceZ+10.1,18,18,3.2,"#aeb5b4");
        component(x,y-23.875*s,faceZ+10.1,18,6.5,3.3,"#24444b");
        for(k=[-1,1])component(x+k*6,y+29.5*s,faceZ+10.1,9,8,3.5,"silver");
    }
    for(y=[22,138]){
        for(s=[-1,1])component(11,y+s*7.62,faceZ,17.78,2.54,8.5,"#131c1d");
        component(11,y,faceZ+8.5,21,17.8,1.6,"#2483a9");
        component(11,y,faceZ+10.1,20,17,8,"#313337");
        component(11,y,faceZ+18.1,21,17.8,1.6,"#254d81");
        component(3,y,faceZ+19.7,8,9,3.6,"silver");
    }
    for(y=[50.73,116.73]) component(8.15,y,faceZ,3.9,4.9,1.75,"#192328");
    component(sdrX,sdrY,faceZ,7,14.65,13.7,"silver");
    // C50 assembly envelope, including its lands. Confirm actual height.
    component(74.1,88.18,faceZ,7.1,5.4,7,"#53595d");
    // Illustrative receiver and antenna, excluded from all print exports.
    component(sdrX,sdrY,faceZ+13.7,body[0],body[1],body[2],"#384348");
    translate([sdrX,sdrY,faceZ+13.7+body[2]]){
        color("#c19847") cylinder(d=7,h=8);
        color("#181f27") translate([0,0,8]) cylinder(d=3.5,h=68);
    }
    component(3.2,81,faceZ,7.3,8.94,3.6,"silver");
    component(w-3.2,80,faceZ,7.3,8.94,3.6,"silver");
    component(50,81.75,faceZ,6,6,1,"#192328");
    component(186,80,faceZ,4,4,1,"#192328");
    component(196.45,91.3,faceZ,8.8,3.9,4,"silver");
    component(196.45,91.3,faceZ+4,3,2,3,"#192328");
    for(p=[[179,55.6],[179,99.4],[159,78]]) {
        component(p[0],p[1],faceZ,3,3,1,"#192328");
        component(p[0]-2.655,p[1]+6.65,faceZ,7,6.6,3.2,"#536065");
    }
}
if(mode=="tray") tray();
else if(mode=="cover") cover();
else if(mode=="cradle") cradle();
else {
    color("#233846")tray();
    board();
    // Allow 3 mm for pads under the optional cradle, in the unvented strip.
    if(showCradle) color("#54758c")translate([dock[0],dock[1],roofZ+roof+3])cradle();
    color([.27,.53,.64,.30])translate([0,0,roofZ+roof])mirror([0,0,1])cover();
}
