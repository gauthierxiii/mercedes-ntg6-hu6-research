// SPDX-License-Identifier: MIT
// Original, synthetic scenes. Coordinates are in reference pixels.
const Dual = (() => {
  const mint = '#79f6dc', white = '#f4f8ff';
  function line(c, points, color, width) {
    c.beginPath();
    for (const [x,y] of points) c.lineTo(x,y);
    c.strokeStyle=color;
    c.lineWidth=width;
    c.stroke();
  }
  function label(c, text, x, y, size, color=white) {
    c.textAlign='center';
    c.font='600 '+size+'px system-ui';
    c.fillStyle=color;
    c.fillText(text,x,y);
  }
  function dial(c,x,value,unit,angle) {
    c.save();
    c.translate(x,360);
    const glow=c.createRadialGradient(0,0,90,0,0,310);
    glow.addColorStop(0,'#08101f');
    glow.addColorStop(.85,'#193454');
    glow.addColorStop(1,'#071021');
    c.fillStyle=glow;
    c.beginPath();
    c.arc(0,0,310,0,Math.PI*2);
    c.fill();
    for(let i=0;i<=60;i++){
      const a=Math.PI*(.75+i/40);
      const at=r=>[r*Math.cos(a),r*Math.sin(a)];
      line(c,[at(i%5?264:240),at(280)],i<=angle?mint:'#7184a1',i%5?4:9);
    }
    label(c,value,0,26,124);
    label(c,unit,0,104,38,mint);
    c.restore();
  }
  function cluster(canvas,mode,step) {
    const c=canvas.getContext('2d');
    c.fillStyle='#08101f';
    c.fillRect(0,0,1920,720);
    if(mode!=='turn'){
      c.save();
      c.fillStyle='#142a40';
      c.fillRect(0,0,1920,720);
      c.translate(960,530+step*3);
      c.rotate(-.29);
      for(let i=-12;i<=12;i++){
        line(c,[[i*154,-1600],[i*154,900]],'#254056',12);
        line(c,[[-1400,i*115],[1400,i*115]],'#2c475e',16);
      }
      line(c,[[-1300,200],[-430,-80],[-170,-710],[900,-920]],'#125880',88);
      c.restore();
      const turn=180+step*3;
      c.lineJoin='round';
      const route=[[960,750],[960,turn],[1170,turn],[1710,turn-460]];
      line(c,route,'#08172c',48);
      line(c,route,mint,24);
      c.fillStyle=white;
      const arrow=new Path2D('M960 465 L1015 590 L960 567 L905 590 Z');
      c.fill(arrow);
      if(mode==='wide') label(c,'48 km/h',240,105,66);
    } else {
      label(c,'↱',960,374,265,mint);
      label(c,'Harbor Road',960,495,66);
    }
    c.fillStyle='#071325';
    c.fillRect(736,24,448,118);
    label(c,'↱  '+(400-step*3)+' m',960,104,64);
    if(mode!=='wide'){
      dial(c,342,'48','km/h',12);
      dial(c,1578,'1.6','× 1000 rpm',16);
    }
  }
  function media(canvas){
    const c=canvas.getContext('2d');
    const g=c.createLinearGradient(0,0,1920,720);
    g.addColorStop(0,'#26346a');
    g.addColorStop(1,'#081628');
    c.fillStyle=g;
    c.fillRect(0,0,1920,720);
    for(let i=0;i<36;i++){
      const h=46+Math.abs(Math.sin(i*.26)*Math.cos(i*.47))*390;
      line(c,[[135+i*16,360-h/2],[135+i*16,360+h/2]],i<21?mint:'#708beb',10);
    }
    label(c,'MEDIA    /    SIMULATION',1280,212,40,mint);
    label(c,'Night Drive',1280,362,112);
    line(c,[[865,466],[1695,466]],'#405172',12);
    line(c,[[865,466],[1205,466]],mint,12);
    label(c,'01:24      /      03:25',1280,555,42);
  }
  return {cluster,media};
})();
