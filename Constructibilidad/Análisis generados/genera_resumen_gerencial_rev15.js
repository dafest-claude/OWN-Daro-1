const pptxgen = require("pptxgenjs");

const NAVY="1E2761", INK="1F2933", MUT="667788", LINE="E4E8EE", CARD="F5F7FA";
const RED="C62828", AMB="B8860B", GRN="2E7D32";

// Provisiones ordenadas por fecha de entrega (Cronograma Ejecutivo Rev15, 26-12-2026)
const P=[
 {c:"33691E", n:"CAT Miron — Transformadores", e:"11-DIC-2026", av:null, avTxt:"sin dato global",
  nota:"FAT parcial pedida el 02-12 · sin novedades", nc:RED, dv:"A verificar", dc:AMB},
 {c:"6A1B9A", n:"HPH — Marshalling (Alemania)",        e:"15-DIC-2026", av:100,
  nota:"Despacho informado por AESA, no por HPH", nc:AMB, dv:"A confirmar", dc:AMB},
 {c:"EF6C00", n:"ABB — PMS",                            e:"17-FEB-2027", av:62,
  nota:"La integración del 16-12 NO se ejecutó", nc:RED, dv:"En riesgo", dc:RED},
 {c:"AD1457", n:"ABB — Sala eléctrica SE#4 (MT)",       e:"25-MAR-2027", av:52,
  nota:"Sin informe nuevo · TGMT con FAT aprobada", nc:GRN, dv:"14 d antes", dc:GRN},
 {c:"C62828", n:"ABB — Sala eléctrica SE#3 (BT)",       e:"23-ABR-2027", av:43,
  nota:"Sin informe nuevo · ing. sin aprobar", nc:RED, dv:"21 d antes", dc:GRN},
 {c:"1565C0", n:"Inauco — PCS / SCADA",                 e:"04-MAY-2027", av:null, avTxt:"ing. 95% · SCADA 64%",
  nota:"1.er informe: entrega RATIFICADA sin desvío", nc:GRN, dv:"Sin desvío", dc:GRN},
 {c:"00838F", n:"HARG — HIMA Argentina (SIS)",          e:"02-JUN-2027", av:null, avTxt:"en lanzamiento",
  nota:"KOM 15/16-12 · cronograma a emitir en enero", nc:AMB, dv:"+72 días", dc:RED},
 {c:"795548", n:"ABB — Ductos de barras",               e:"08-JUL-2027", av:24,
  nota:"Ing. básica emitida · PLAZO SIN CONFIRMAR", nc:RED, dv:"+28 días", dc:RED},
];

const KPI=[
 {l:"Cierre del camino crítico", v:"02-JUN-2027", d:"Sin cambio · HPH → HARG → Inauco", c:AMB},
 {l:"La fecha que ya no se cumple", v:"16-FEB-2027", d:"Pre-iFAT de Inauco sin los tableros de HIMA", c:RED},
 {l:"Inauco — 1.er informe de avance", v:"Ing. 95%", d:"SCADA 64% · PLC 45% · entrega sin desvío", c:GRN},
 {l:"Puntos de atención abiertos",v:"26",          d:"20 en severidad alta · 5 nuevos · 1 reabierto", c:AMB},
];

const ACC=[
 {t:"Resolver la secuencia del 16-02-2027", u:"PA-05",
  d:"La adecuación no cierra antes del 01-03 ni en el mejor caso. Ya no es recuperable: hay que decidir qué se mueve."},
 {t:"Definir las señales, una sola vez", u:"PA-16 / PA-28 / PA-11",
  d:"Mapa Modbus, matrices causa-efecto, lista de I/O y filosofía de operación: los esperan ABB, Inauco y HIMA a la vez."},
 {t:"Cerrar la 2.ª OC de HIMA y el paro", u:"PA-26 / PA-27",
  d:"Alcance en HOLD y 17 intervenciones sobre gabinetes existentes, 5 dentro del paro, a seis semanas vista."},
 {t:"Emitir las OC de los adicionales", u:"PA-25",
  d:"Vencen el 31-12 y una trae barreras que frenan el montaje del tablero 7A, el de cero holgura."},
 {t:"Aprobar la ingeniería de las salas", u:"PA-08",
  d:"Cuarto mes pendiente y los dos shelters YA EN FABRICACIÓN: se sigue pagando en acero."},
 {t:"Emitir la carta de crédito de HPH", u:"PA-14",
  d:"Ocho semanas vencida, con los gabinetes ya despachados y la apertura fijada para enero."},
];

const pres=new pptxgen();
pres.layout="LAYOUT_WIDE";                 // 13.3 x 7.5
pres.author="AESA"; pres.title="Provisiones críticas CPF-2 — resumen gerencial (Rev 15)";
pres.theme={ headFontFace:"Cambria", bodyFontFace:"Calibri" };

const s=pres.addSlide();
s.background={ color:"FFFFFF" };

// ---------- encabezado ----------
s.addText("Provisiones críticas CPF-2 · estado al 26-12-2026",
 { x:0.5, y:0.28, w:10.9, h:0.46, fontSize:26, bold:true, color:NAVY,
   fontFace:"Cambria", isTextBox:true, margin:0, objectName:"titulo" });
s.addText("Cronograma ejecutivo de provisiones críticas · ocho provisiones · seguimiento para PPSA",
 { x:0.5, y:0.80, w:10.9, h:0.28, fontSize:12.5, color:MUT, isTextBox:true, margin:0, objectName:"subtitulo" });
s.addShape(pres.ShapeType.roundRect,
 { x:11.65, y:0.32, w:1.15, h:0.52, rectRadius:0.1, fill:{ color:NAVY }, line:{ color:NAVY }, objectName:"badgeRev" });
s.addText("Rev 15", { x:11.65, y:0.32, w:1.15, h:0.52, fontSize:13, bold:true, color:"FFFFFF",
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
    s.addText(p.avTxt||"sin dato global", { x:CB, y:y+0.13, w:1.72, h:0.2, fontSize:8.6, italic:true, color:MUT, isTextBox:true, margin:0, objectName:"av"+i });
  }else{
    s.addShape(pres.ShapeType.roundRect, { x:CB, y:y+0.15, w:1.1, h:0.13, rectRadius:0.06, fill:{ color:LINE }, line:{ color:LINE }, objectName:"bg"+i });
    if(p.av>0) s.addShape(pres.ShapeType.roundRect, { x:CB, y:y+0.15, w:Math.max(1.1*p.av/100,0.07), h:0.13, rectRadius:0.06, fill:{ color:p.c }, line:{ color:p.c }, objectName:"bf"+i });
    s.addText(p.av+"%", { x:CP, y:y+0.09, w:0.55, h:0.24, fontSize:11, bold:true, color:(p.av<=6?RED:INK), isTextBox:true, margin:0, objectName:"pc"+i });
  }
  s.addText(p.dv, { x:CD, y:y+0.09, w:1.18, h:0.24, fontSize:10, bold:(p.dc===RED), color:p.dc,
     isTextBox:true, margin:0, objectName:"dv"+i });
});
s.addText("Desvío medido contra la fecha CONTRACTUAL en las salas eléctricas y contra el plan original de cada proveedor en el resto. Inauco no declara un avance global único: su informe Nº1 da ingeniería 95%, SCADA 64% y PLC 45%. HARG tiene contrato desde el 25-11, pero su cronograma propio se emite en enero: el +72 d es un cálculo de AESA.",
 { x:LX, y:6.60, w:LW, h:0.2, fontSize:8, italic:true, color:MUT, isTextBox:true, margin:0, objectName:"notaDesvio" });

// ---------- panel derecho: foco gerencial ----------
const RX=8.62, RW=4.18;
s.addShape(pres.ShapeType.roundRect, { x:RX, y:2.46, w:RW, h:4.38, rectRadius:0.08,
   fill:{ color:CARD }, line:{ color:LINE, width:1 }, objectName:"panelDer" });
s.addText("Foco gerencial", { x:RX+0.22, y:2.60, w:RW-0.44, h:0.26, fontSize:13, bold:true, color:NAVY,
   fontFace:"Cambria", isTextBox:true, margin:0, objectName:"hdrFoco" });
s.addText([
  { text:"La fecha de cierre ", options:{ bold:false } },
  { text:"no se movió", options:{ bold:true } },
  { text:", pero el primer informe de Inauco fija una condición que ", options:{ bold:false } },
  { text:"el plan no puede cumplir", options:{ bold:true } },
  { text:": los tableros de HIMA terminados el ", options:{ bold:false } },
  { text:"16-02-2027", options:{ bold:true } },
  { text:". Y HIMA Argentina arrancó con parte del alcance en HOLD.", options:{ bold:false } },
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
s.addText("Fuentes: Inauco informe de avance Nº 1 C5155 - 129-008 (21-12-26, período 28-07 al 18-12-26) · minutas de las reuniones de lanzamiento de HIMA Argentina del 15, 16 y 21-12-26, OC 4900123904 (20-11-26, aceptada el 25-11-26) · relevamiento AESA de tareas sobre gabinetes existentes (16-12-26) y planilla de reservas Rev 6 (09-12-26) · "+
          "ABB PMS informe de avance Nº 6 (E-2611027, 30-11-26) · ABB Salas Eléctricas informe de avance Nº 7 (R-2631036_A, 10-12-26) · ABB Salas y Ductos 5155-00-0009-VE-CO-PG-001 Rev 0 (14-10-26) · CAT Miron acta de inspección IN-FC-CAT-19082-261021 (21-10-26) y pedido de FAT parcial del 02-12-26 · HPH Supplier Progress Report Nº 1 (15-10-26).",
 { x:0.5, y:6.92, w:12.3, h:0.44, fontSize:7.8, color:MUT, isTextBox:true, margin:0,
   lineSpacingMultiple:1.1, objectName:"fuentes" });

s.addNotes("Resumen de una página del Cronograma Ejecutivo de Provisiones Críticas Rev15 (26-12-2026). "+
 "Dos provisiones que estaban en silencio volvieron a hablar y las dos son del camino crítico. "+
 "(1) INAUCO PRESENTÓ EL PRIMER INFORME DE AVANCE DE TODA LA GESTIÓN (21-12-2026, período 28-07 al 18-12-2026). Reemplaza el 6% estimado por datos reales: ingeniería 95% con 36 de 38 documentos en Rev.0 y aprobados por AESA, 83 revisiones en 13 envíos, hardware crítico recibido en plazo e inspeccionado por AESA el 27-11 con resultado satisfactorio, repuestos entregados el 04-12, configuración de SCADA 64% y de PLC 45%, certificación de materiales 74% y de servicios 18%. La entrega de los cinco equipos el 04-05-2027 queda RATIFICADA con cero días de desvío. La ingeniería para construcción de los tableros 7A, 7B y COM-07 se emitió en fecha el 20-11 y AESA la aprobó entre el 9 y el 11-12. "+
 "(2) EL DATO QUE REORDENA EL CRONOGRAMA, y es el titular de esta revisión: el mismo informe fija que los tableros de HIMA deben estar FINALIZADOS para el inicio de la Pre-iFAT, el 16-02-2027. Con el corrimiento de 72 días la adecuación de HARG termina el 11-04-2027, 54 días tarde; y aun arrancándola el 18-01, la semana de la apertura conjunta de los gabinetes, las seis semanas cierran el 01-03, dos semanas tarde. Para llegar al 16-02 habría que haber empezado el 05-01, con los tableros todavía en aduana. PA-05 deja de ser una oportunidad de recuperar margen y pasa a ser un desfase determinado que hay que administrar: o se corre la Pre-iFAT, o se parte la adecuación priorizando los tableros que la FAT necesita primero. "+
 "(3) HIMA ARGENTINA LANZÓ EL PROYECTO: OC 4900123904 de servicios del sistema de seguridad, KOM administrativa el 15-12, KOM técnica el 16-12 con Pluspetrol presente y una segunda reunión técnica el 21-12 que revisó ocho gabinetes uno por uno. Se comprometió a entregar el cronograma detallado a fines de diciembre o, como máximo, la primera semana de enero: ese documento debe reemplazar nuestro cálculo de 72 días. Pero hay una SEGUNDA ORDEN DE COMPRA EN NEGOCIACIÓN y puntos del alcance en condición de HOLD: HIMA pidió postergar las KOM hasta recibirla y AESA decidió avanzar igual. "+
 "(4) APARECE UN FRENTE DE TRABAJO NUEVO: diecisiete intervenciones sobre gabinetes existentes, cinco de ellas dentro del PARO DE PLANTA DE FEBRERO DE 2027, en los shelters INS004 e INS005. HIMA declaró que no estaban completamente identificadas en el alcance inicial y que completarlas antes de febrero podría resultar difícil por los tiempos de ingeniería y materiales. En las diecisiete se repite la misma decisión sin tomar: si se monta bornera frontera de campo, y entonces HIMA provee los bornes y hace el cross wiring, o si el multipar va directo a la bornera spare. El paro está a seis semanas y su alcance no está ni cerrado ni contratado. "+
 "(5) LA PRUEBA DE INTEGRACIÓN PCS-PMS NO SE HIZO. Prevista el 01-02/12, movida por ABB al 16-12 y finalmente reprogramada POR AESA a enero o febrero de 2027, sin fecha. Es la tercera caída y la primera por decisión del EPC. La causa es la misma de siempre: la tabla Modbus del PMS, que Inauco pidió por última vez el 10-12 y necesita antes del 31-12. PA-03 se reabre. "+
 "(6) EL PATRÓN, AHORA CON NOMBRE: el mismo paquete de definiciones —señales cableadas, mapa Modbus, matrices causa-efecto, lista de I/O, filosofía de operación y listado de alarmas— lo esperan ABB para configurar el PMS, Inauco para cerrar una configuración cuyo freezing point venció el 07-12, y HIMA para arrancar la ingeniería del SIS: seis de los diez documentos que AESA le debe enviar están EN ELABORACIÓN. Conviene resolverlo una sola vez, para los tres. "+
 "(7) Un alcance que no es de nadie: las reservas del gabinete 600-SSS-MC-001 de Generación llevan ONCE MESES sin definición de Pluspetrol, con cuatro pedidos sin respuesta. AESA dejó constancia de que no compró hardware ni contrató adecuación para ese gabinete. Faltan bornes de marshalling, cableado de cruzada entre FTA y borneras de campo y alimentaciones para cinco transmisores AT. Nuevo PA-29. "+
 "(8) HPH dio su primera señal en dos meses y medio, pero por boca de AESA: los tres gabinetes estaban previstos para despacho la semana del 16-12 y la apertura conjunta de AESA, HIMA, Pluspetrol e Inauco quedó fijada tentativamente para la semana del 18-01-2027. El destino sigue abierto —base de Inauco o laboratorio de HIMA Argentina— y de eso depende dónde se hacen las seis semanas de adecuación. "+
 "Puntos de atención: 26 abiertos, 20 de severidad alta. Cinco nuevos (PA-25 adicionales de Inauco sin OC, PA-26 segunda OC en negociación, PA-27 paro de febrero, PA-28 documentos en elaboración, PA-29 reservas de Generación) y uno reabierto (PA-03). "+
 "Febrero de 2027 es el mes más cargado del proyecto: cierre de construcción de tableros de Inauco y arranque de la Pre-iFAT el 16, FAT de la sala SE#4 del 22 al 26 en Mendoza y el paro de planta. Llega con tres definiciones sin tomar.");

pres.writeFile({ fileName: process.argv[2] }).then(f=>console.log("OK",f));
