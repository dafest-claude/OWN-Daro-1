const pptxgen = require("pptxgenjs");

const NAVY="1E2761", INK="1F2933", MUT="667788", LINE="E4E8EE", CARD="F5F7FA";
const RED="C62828", AMB="B8860B", GRN="2E7D32";

// Provisiones ordenadas por fecha de entrega (Cronograma Ejecutivo Rev14, 11-12-2026)
const P=[
 {c:"33691E", n:"CAT Miron — Transformadores", e:"11-DIC-2026", av:null,
  nota:"FAT PARCIAL pedida el 02-12 · entregas sin acta", nc:RED, dv:"A verificar", dc:AMB},
 {c:"6A1B9A", n:"HPH — Marshalling (Alemania)",        e:"15-DIC-2026", av:100,
  nota:"Entrega esta semana · 2 meses sin informe", nc:AMB, dv:"Sin desvío", dc:GRN},
 {c:"EF6C00", n:"ABB — PMS",                            e:"17-FEB-2027", av:62,
  nota:"Fabricación 25%: sólo la platina de la maqueta", nc:RED, dv:"En riesgo", dc:RED},
 {c:"AD1457", n:"ABB — Sala eléctrica SE#4 (MT)",       e:"25-MAR-2027", av:52,
  nota:"TGMT fabricados con FAT APROBADA", nc:GRN, dv:"14 d antes", dc:GRN},
 {c:"C62828", n:"ABB — Sala eléctrica SE#3 (BT)",       e:"23-ABR-2027", av:43,
  nota:"Shelter en corte de perfiles · ing. sin aprobar", nc:RED, dv:"21 d antes", dc:GRN},
 {c:"1565C0", n:"Inauco — PCS / SCADA",                 e:"04-MAY-2027", av:6,
  nota:"Sin corrimientos · integración PCS↔PMS 16-12", nc:MUT, dv:"Sin desvío", dc:GRN},
 {c:"00838F", n:"HARG — HIMA Argentina (SIS)",          e:"02-JUN-2027", av:0,
  nota:"OC COLOCADA 20-11 · ACEPTADA 25-11", nc:GRN, dv:"+72 días", dc:RED},
 {c:"795548", n:"ABB — Ductos de barras",               e:"08-JUL-2027", av:24,
  nota:"Ing. básica emitida · PLAZO SIN CONFIRMAR", nc:RED, dv:"+28 días", dc:RED},
];

const KPI=[
 {l:"Cierre del camino crítico", v:"02-JUN-2027", d:"+9 días · HPH → HARG → Inauco", c:RED},
 {l:"Última entrega del paquete", v:"08-JUL-2027", d:"Ductos de barras — sin confirmar", c:RED},
 {l:"Primeras FAT aprobadas",     v:"3 de 8",      d:"TGMT-001/002 y CCM-005 · UPS con reparos", c:GRN},
 {l:"Puntos de atención abiertos",v:"20",          d:"13 en severidad alta · 3 nuevos · 2 cerrados", c:AMB},
];

const ACC=[
 {t:"Aprobar la ingeniería de las salas", u:"PA-08",
  d:"Tercer mes pendiente y los dos shelters YA EN FABRICACIÓN: ahora se paga en acero."},
 {t:"Emitir la carta de crédito de HPH", u:"PA-14",
  d:"Vencida hace seis semanas, con la entrega DAP comprometida para el 15-12."},
 {t:"Adelantar la adecuación de HARG", u:"PA-05",
  d:"Hay 5 semanas de holgura sin usar: es lo único recuperable del camino crítico."},
 {t:"Aprobar la ing. básica de ductos", u:"PA-07",
  d:"ABB la pide en diciembre, junto con la conexión a trafos Miron y la soportería."},
 {t:"Definir la FAT parcial de CAT", u:"PA-23",
  d:"Pedida el 02-12 sin alcance. Cuatro entregas comprometidas y ninguna acta."},
 {t:"Reclamar el armado del PMS", u:"PA-18",
  d:"Pronóstico propio de ABB: 75% a fin de diciembre contra fin de armado el 17-12."},
];

const pres=new pptxgen();
pres.layout="LAYOUT_WIDE";                 // 13.3 x 7.5
pres.author="AESA"; pres.title="Provisiones críticas CPF-2 — resumen gerencial (Rev 14)";
pres.theme={ headFontFace:"Cambria", bodyFontFace:"Calibri" };

const s=pres.addSlide();
s.background={ color:"FFFFFF" };

// ---------- encabezado ----------
s.addText("Provisiones críticas CPF-2 · estado al 11-12-2026",
 { x:0.5, y:0.28, w:10.9, h:0.46, fontSize:26, bold:true, color:NAVY,
   fontFace:"Cambria", isTextBox:true, margin:0, objectName:"titulo" });
s.addText("Cronograma ejecutivo de provisiones críticas · ocho provisiones · seguimiento para PPSA",
 { x:0.5, y:0.80, w:10.9, h:0.28, fontSize:12.5, color:MUT, isTextBox:true, margin:0, objectName:"subtitulo" });
s.addShape(pres.ShapeType.roundRect,
 { x:11.65, y:0.32, w:1.15, h:0.52, rectRadius:0.1, fill:{ color:NAVY }, line:{ color:NAVY }, objectName:"badgeRev" });
s.addText("Rev 14", { x:11.65, y:0.32, w:1.15, h:0.52, fontSize:13, bold:true, color:"FFFFFF",
   align:"center", valign:"middle", isTextBox:true, margin:0, objectName:"badgeRevTxt" });

// ---------- KPIs ----------
const kw=2.8875, kx=[0.5, 3.6375, 6.775, 9.9125];
KPI.forEach((k,i)=>{
  s.addShape(pres.ShapeType.roundRect,
   { x:kx[i], y:1.26, w:kw, h:0.98, rectRadius:0.07, fill:{ color:CARD }, line:{ color:LINE, width:1 },
     objectName:"kpiBox"+i });
  s.addText(k.l.toUpperCase(), { x:kx[i]+0.18, y:1.34, w:kw-0.36, h:0.2, fontSize:8.5, bold:true,
     color:MUT, charSpacing:0.6, isTextBox:true, margin:0, objectName:"kpiL"+i });
  s.addText(k.v, { x:kx[i]+0.18, y:1.54, w:kw-0.36, h:0.34, fontSize:21, bold:true, color:k.c,
     fontFace:"Cambria", isTextBox:true, margin:0, objectName:"kpiV"+i });
  s.addText(k.d, { x:kx[i]+0.18, y:1.92, w:kw-0.36, h:0.26, fontSize:9, color:MUT,
     isTextBox:true, margin:0, objectName:"kpiD"+i });
});

// ---------- panel izquierdo: provisiones ----------
const LX=0.5, LW=7.8;
s.addText("Entregas comprometidas por provisión", { x:LX, y:2.46, w:LW, h:0.26, fontSize:13, bold:true,
   color:NAVY, fontFace:"Cambria", isTextBox:true, margin:0, objectName:"hdrProv" });

const CN=LX+0.32, CE=LX+3.28, CB=LX+4.72, CP=LX+5.92, CD=LX+6.60;
s.addText("PROVISIÓN", { x:CN, y:2.78, w:2.9, h:0.18, fontSize:8, bold:true, color:MUT, charSpacing:0.6, isTextBox:true, margin:0, objectName:"thP" });
s.addText("ENTREGA",   { x:CE, y:2.78, w:1.4, h:0.18, fontSize:8, bold:true, color:MUT, charSpacing:0.6, isTextBox:true, margin:0, objectName:"thE" });
s.addText("AVANCE",    { x:CB, y:2.78, w:1.2, h:0.18, fontSize:8, bold:true, color:MUT, charSpacing:0.6, isTextBox:true, margin:0, objectName:"thA" });
s.addText("DESVÍO",    { x:CD, y:2.78, w:1.2, h:0.18, fontSize:8, bold:true, color:MUT, charSpacing:0.6, isTextBox:true, margin:0, objectName:"thD" });

const Y0=2.98, RH=0.45;
P.forEach((p,i)=>{
  const y=Y0+i*RH;
  if(i>0) s.addShape(pres.ShapeType.line, { x:LX, y:y-0.03, w:LW, h:0, line:{ color:LINE, width:0.75 }, objectName:"sep"+i });
  s.addShape(pres.ShapeType.ellipse, { x:LX, y:y+0.10, w:0.15, h:0.15, fill:{ color:p.c }, line:{ color:p.c }, objectName:"dot"+i });
  s.addText(p.n, { x:CN, y:y+0.02, w:2.95, h:0.22, fontSize:11.5, bold:true, color:INK, isTextBox:true, margin:0, objectName:"nm"+i });
  s.addText(p.nota, { x:CN, y:y+0.23, w:2.88, h:0.2, fontSize:9, color:p.nc, bold:p.nc===RED, isTextBox:true, margin:0, objectName:"nt"+i });
  s.addText(p.e, { x:CE, y:y+0.10, w:1.4, h:0.26, fontSize:13, bold:true, color:p.c, fontFace:"Cambria", isTextBox:true, margin:0, objectName:"en"+i });
  if(p.av===null){
    s.addText("sin dato global", { x:CB, y:y+0.13, w:1.5, h:0.2, fontSize:9, italic:true, color:MUT, isTextBox:true, margin:0, objectName:"av"+i });
  }else{
    s.addShape(pres.ShapeType.roundRect, { x:CB, y:y+0.15, w:1.1, h:0.13, rectRadius:0.06, fill:{ color:LINE }, line:{ color:LINE }, objectName:"bg"+i });
    if(p.av>0) s.addShape(pres.ShapeType.roundRect, { x:CB, y:y+0.15, w:Math.max(1.1*p.av/100,0.07), h:0.13, rectRadius:0.06, fill:{ color:p.c }, line:{ color:p.c }, objectName:"bf"+i });
    s.addText(p.av+"%", { x:CP, y:y+0.09, w:0.55, h:0.24, fontSize:11, bold:true, color:(p.av<=6?RED:INK), isTextBox:true, margin:0, objectName:"pc"+i });
  }
  s.addText(p.dv, { x:CD, y:y+0.09, w:1.18, h:0.24, fontSize:10, bold:(p.dc===RED), color:p.dc,
     isTextBox:true, margin:0, objectName:"dv"+i });
});
s.addText("Desvío medido contra la fecha CONTRACTUAL en las salas eléctricas y contra el plan original de cada proveedor en el resto. El PMS figura «en riesgo»: el avance ponderado supera al plan pero la única fabricación declarada es la platina de la maqueta.",
 { x:LX, y:6.62, w:LW, h:0.2, fontSize:8, italic:true, color:MUT, isTextBox:true, margin:0, objectName:"notaDesvio" });

// ---------- panel derecho: foco gerencial ----------
const RX=8.62, RW=4.18;
s.addShape(pres.ShapeType.roundRect, { x:RX, y:2.46, w:RW, h:4.38, rectRadius:0.08,
   fill:{ color:CARD }, line:{ color:LINE, width:1 }, objectName:"panelDer" });
s.addText("Foco gerencial", { x:RX+0.22, y:2.60, w:RW-0.44, h:0.26, fontSize:13, bold:true, color:NAVY,
   fontFace:"Cambria", isTextBox:true, margin:0, objectName:"hdrFoco" });
s.addText([
  { text:"La OC de ", options:{ bold:false } },
  { text:"HIMA Argentina se colocó", options:{ bold:true } },
  { text:" y el cierre del paquete queda en ", options:{ bold:false } },
  { text:"02-06-2027", options:{ bold:true } },
  { text:". Llegaron las primeras FAT aprobadas, pero los dos shelters ", options:{ bold:false } },
  { text:"se fabrican sin ingeniería aprobada", options:{ bold:true } },
  { text:".", options:{ bold:false } },
], { x:RX+0.22, y:2.86, w:RW-0.44, h:0.84, fontSize:10, color:INK, isTextBox:true, margin:0,
     valign:"top", lineSpacingMultiple:1.08, objectName:"claim" });

s.addText("DECISIONES Y ACCIONES INMEDIATAS", { x:RX+0.22, y:3.76, w:RW-0.44, h:0.2, fontSize:8.5,
   bold:true, color:MUT, charSpacing:0.6, isTextBox:true, margin:0, objectName:"hdrAcc" });

const AY=3.98, AH=0.455;
ACC.forEach((a,i)=>{
  const y=AY+i*AH;
  s.addShape(pres.ShapeType.ellipse, { x:RX+0.22, y:y+0.03, w:0.22, h:0.22, fill:{ color:NAVY }, line:{ color:NAVY }, objectName:"num"+i });
  s.addText(String(i+1), { x:RX+0.22, y:y+0.03, w:0.22, h:0.22, fontSize:9.5, bold:true, color:"FFFFFF",
     align:"center", valign:"middle", isTextBox:true, margin:0, objectName:"numT"+i });
  s.addText([
    { text:a.t, options:{ bold:true, color:INK } },
    { text:"   "+a.u, options:{ bold:true, color:RED, fontSize:8.5 } },
  ], { x:RX+0.52, y:y, w:RW-0.74, h:0.2, fontSize:10, isTextBox:true, margin:0, objectName:"accT"+i });
  s.addText(a.d, { x:RX+0.52, y:y+0.185, w:RW-0.74, h:0.32, fontSize:8.4, color:MUT,
     isTextBox:true, margin:0, lineSpacingMultiple:1.06, objectName:"accD"+i });
});

// ---------- pie ----------
s.addText("Fuentes: ABB PMS informe de avance Nº 6 (E-2611027, 30-11-26) · ABB Salas Eléctricas informe de avance Nº 7 (R-2631036_A, 10-12-26) · ABB Salas y Ductos 5155-00-0009-VE-CO-PG-001 Rev 0 «Para construcción» (14-10-26) · "+
          "CAT Miron acta de inspección IN-FC-CAT-19082-261021 (21-10-26) y pedido de FAT parcial del 02-12-26 · Inauco 5155-00-0029-VE-CA-PG-001 Rev 0 (23-10-26) · HPH Supplier Progress Report Nº 1 (15-10-26) · HARG PSCH_CPF2_Rev3 con corrimiento +72 d (OC 20-11-26, aceptada 25-11-26).",
 { x:0.5, y:6.92, w:12.3, h:0.44, fontSize:7.8, color:MUT, isTextBox:true, margin:0,
   lineSpacingMultiple:1.1, objectName:"fuentes" });

s.addNotes("Resumen de una página del Cronograma Ejecutivo de Provisiones Críticas Rev14 (11-12-2026). "+
 "Lo que cambió: (1) LA ORDEN DE COMPRA DE HIMA ARGENTINA SE COLOCÓ el 20-11-2026 y el proveedor la ACEPTÓ el 25-11-2026. PA-04 se cierra. El corrimiento queda fijado en 72 días corridos y el cierre del camino crítico pasa del 24-05-2027 al 02-06-2027. Las tres postergaciones de la OC costaron 23 días sobre la fecha final del paquete. "+
 "(2) Informe ABB Salas Nº7 del 10-12-2026: PRIMERAS FAT APROBADAS DEL PAQUETE. Los dos tableros de media tensión 102-TGMT-001 y 002 están fabricados con FAT aprobada, y el CCM-005 también; el CCM-006 está fabricado y en ensayos internos y el CCM-007 en proceso final. Treinta documentos de calidad aprobados. La FAT del sistema UPS, en cambio, se realizó con observaciones que siguen abiertas: nuevo PA-22. "+
 "(3) La contracara: la sala 3 está en etapa temprana de fabricación (corte de perfiles) y la sala 4 al 40%, las dos SIN la ingeniería constructiva aprobada, que ABB reclama por tercer mes consecutivo y eleva a acción requerida de AESA para diciembre. PA-08 cambia de naturaleza: ya no es un freezing point vencido sino fabricación en marcha sobre ingeniería no liberada. Es el riesgo más caro del paquete. "+
 "(4) Informe ABB PMS Nº6 del 30-11-2026: avance 62% contra 59% previsto, con Fabricación y Configuración arrancadas al 25%. El reparo es cualitativo: la única actividad física declarada es la platina para la maqueta del 16-12, y el pronóstico del propio ABB para fin de diciembre es 75%, con el fin de armado comprometido para el 17-12. La prueba de integración PCS-PMS se movió del 30-11 al 16-12, lo que disuelve la colisión de witness que señalaba la Rev13: PA-19 se cierra. Los procedimientos de FAT y SAT se postergan por segundo mes. "+
 "(5) Ductos de barras: ingeniería básica emitida para aprobación, ingeniería al 80%. ABB pide a AESA, en diciembre, aprobarla y definir la conexión con los transformadores de Miron y la soportería exterior. El plazo de EAE sigue en tbd por tercer mes. "+
 "(6) CAT Miron solicitó una FAT parcial el 02-12-2026, sin alcance definido, y no hay acta de recepción de ninguna de las cuatro entregas comprometidas: nuevo PA-23. "+
 "Puntos de atención: 20 abiertos, 13 de severidad alta. Tres nuevos (PA-22 FAT del UPS con observaciones, PA-23 FAT parcial de CAT, PA-24 certificación de diciembre condicionada) y dos cerrados (PA-04 y PA-19). "+
 "En 7 de las 8 provisiones el pendiente crítico sigue siendo un insumo de AESA. Dos proveedores del camino crítico, HPH e Inauco, llevan dos meses sin emitir informe.");

pres.writeFile({ fileName: process.argv[2] }).then(f=>console.log("OK",f));
