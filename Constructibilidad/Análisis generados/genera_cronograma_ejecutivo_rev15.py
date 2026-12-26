#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
CRONOGRAMA EJECUTIVO — Provisiones críticas CPF-2 (Rev15, 2026-12-26).

REV15 (26-12-2026) — qué cambió respecto de la Rev14:
  1) INAUCO: se incorpora el PRIMER INFORME DE AVANCE DE TODA LA GESTIÓN (C5155 - 129-008 -
     Informe 1, 21-12-2026, período 28-07 al 18-12-2026). Cierra dos meses de silencio y
     reemplaza el 6% estimado por datos reales: ingeniería 95% (36 de 38 documentos en Rev.0
     y aprobados), hardware crítico recibido en plazo e INSPECCIONADO POR AESA el 27-11-2026
     con resultado satisfactorio, repuestos entregados el 04-12-2026, SCADA 64% y PLC 45%.
     La entrega de tableros del 04-05-2027 se mantiene sin cambios.
  2) INAUCO: la INGENIERÍA PARA CONSTRUCCIÓN de los tableros 7A, 7B y COM-07 se emitió en
     Rev.0 el 20-11-2026 (en fecha) y AESA la aprobó con observaciones menores entre el 9 y
     el 11-12-2026, devuelta el 14-12 (VE-TE-TR-0028). El Requisito 3 queda CUMPLIDO.
  3) INAUCO: las PRUEBAS DE INTEGRACIÓN CON ABB en Buenos Aires, previstas para el 1 y 2 de
     diciembre y reprogramadas por ABB al 16-12, FUERON REPROGRAMADAS POR AESA a enero o
     febrero de 2027, sin fecha. La prueba del 16-12 NO SE HIZO. PA-03 se REABRE.
  4) INAUCO: el FREEZING POINT DE CONFIGURACIÓN (16 semanas antes de la iFAT, alrededor del
     07-12-2026) ESTÁ VENCIDO. Siguen pendientes de AESA la filosofía de operación, el
     databook de vendors, la documentación de HIMA (tabla Modbus y configuración) y el
     listado de alarmas de SCADA, reclamados formalmente el 10-12-2026. PA-16 reformulado.
  5) INAUCO: los tableros de HIMA deben estar TERMINADOS para el inicio de la Pre-iFAT, el
     16-02-2027. Con el corrimiento de 72 días la adecuación de HARG recién termina el
     11-04-2027: son 54 días de desfase y, aun recuperando toda la holgura, la adecuación
     no puede cerrar antes del 01-03-2027. PA-05 deja de ser una optimización posible y
     pasa a ser un incumplimiento de secuencia ya determinado.
  6) INAUCO: tres cotizaciones de adicionales (P00208, P00209 y P00214) siguen sin OC, con
     fecha límite 31-12-2026; el Adicional 2 incluye barreras que deben montarse en el
     tablero 7A. Nuevo PA-25.
  7) HARG: la OC aceptada el 25-11-2026 es la 4900123904, SERVICIOS DEL SISTEMA DE
     SEGURIDAD. Se realizaron la KOM administrativa (15-12), la KOM técnica (16-12) y una
     segunda reunión técnica (21-12). HIMA se comprometió a presentar su cronograma
     detallado a fines de diciembre o, como máximo, la primera semana de enero de 2027.
  8) HARG: hay una SEGUNDA ORDEN DE COMPRA EN NEGOCIACIÓN y parte del alcance quedó en
     condición de HOLD hasta que se formalice. HIMA pidió postergar la KOM hasta recibirla.
     Nuevo PA-26.
  9) HARG: aparece un FRENTE DE TRABAJO NUEVO —la intervención de los gabinetes existentes
     en el PARO DE PLANTA DE FEBRERO DE 2027—, con 5 tareas dentro del paro y 12 fuera de
     él. HIMA declaró que esas actividades NO ESTABAN COMPLETAMENTE IDENTIFICADAS en el
     alcance inicialmente considerado y que completarlas antes de febrero podría resultar
     difícil. Nuevo PA-27.
 10) HARG: de los 10 documentos de ingeniería que AESA debe enviar a HIMA, SEIS ESTÁN EN
     ELABORACIÓN, incluidas las tres matrices causa-efecto y la lista de I/O. Nuevo PA-28.
 11) GENERACIÓN: las reservas del gabinete 600-SSS-MC-001 están pendientes de definición de
     Pluspetrol desde el 30-01-2026, con cuatro pedidos sin respuesta. AESA no está
     comprando hardware ni servicio de adecuación para ese gabinete. Nuevo PA-29.
 12) HPH: AESA informó en la KOM del 16-12 que los tres gabinetes estaban previstos para
     despacho hacia INAUCO esa misma semana, y se fijó una apertura e inspección conjunta
     AESA/HIMA/PPSA/Inauco para la semana del 18-01-2027. Es la primera confirmación de
     movimiento desde el 15-10-2026, aunque el proveedor sigue sin emitir informe.

Cambios de la Rev14 respecto de la Rev13:
  1) HARG (HIMA ARGENTINA): LA ORDEN DE COMPRA SE COLOCÓ EL 20-11-2026 y el proveedor
     la ACEPTÓ EL 25-11-2026. PA-04 se CIERRA. El corrimiento de las actividades propias
     pasa de 63 a 72 días corridos (14-09-26 -> 25-11-26, anclado en la aceptación, que
     es cuando el proveedor queda contractualmente comprometido). EL CIERRE DEL CAMINO
     CRÍTICO SE MUEVE DEL 24-05-2027 AL 02-06-2027.
  2) ABB PMS: se incorpora el informe de avance Nº 6 (E-2611027, 30-11-2026). Avance
     noviembre 62% REAL contra 59% previsto (+3 puntos): la Fabricación arrancó al 25%
     y la Configuración al 25% cuando se preveía 0%. PERO la única actividad física que
     el informe declara es la PLATINA para la maqueta del 16-12; los tableros de SE#3 y
     SE#4 figuran en «continuar» sin avance reportado. PA-18 se reformula.
  3) ABB PMS: la prueba de integración PMS/CCM/PCS con maqueta se MUEVE de la semana del
     30-11 al 16-12-2026 (2 días). Con eso se DISUELVE la colisión de witness del 30-11:
     PA-19 se CIERRA. Los procedimientos de FAT y SAT vuelven a figurar como «eventos del
     próximo mes»: segunda postergación consecutiva, PA-21 se agrava.
  4) ABB SALAS: se incorpora el informe de avance Nº 7 (R-2631036_A, 10-12-2026). Hitos
     reales del período: CCM-005 fabricado con FAT APROBADA, TGMT-001 y 002 fabricados
     con FAT APROBADA, CCM-006 fabricado en ensayos internos, CCM-007 en fabricación
     final, UPS y baterías fabricado con FAT REALIZADA CON OBSERVACIONES SIN CERRAR
     (nuevo PA-22). Documentación de calidad: ~30 documentos aprobados.
  5) ABB SALAS: la SALA 3 entró en fabricación (corte de perfiles estructurales) SIN la
     ingeniería constructiva aprobada, que ABB vuelve a reclamar a AESA para diciembre.
     PA-08 se agrava: ya no es un freezing point vencido, es fabricación en marcha sobre
     ingeniería no liberada.
  6) DUCTOS DE BARRAS: diseño 3D avanzado e ingeniería básica EMITIDA PARA APROBACIÓN.
     ABB requiere de AESA, en diciembre, la aprobación de esa ingeniería y la definición
     de la conexión con los transformadores de Miron y de la soportería exterior. La
     entrega en origen de EAE (Turquía) sigue en «tbd». PA-07 se actualiza.
  7) CAT MIRON: el proveedor SOLICITÓ FAT PARCIAL el 02-12-2026. Da fecha a una parte de
     los 14 puntos de retención del PIE, pero deja el resto sin convocar y confirma que
     la provisión se libera por lotes. Nuevo PA-23.
  8) CERTIFICACIÓN: ABB Salas programa para diciembre USD 1.380.029,55 (OC 45089944971) y
     USD 377.156,58 (OC 45089944973). Dos hitos quedan condicionados a acciones de AESA:
     la inspección de cajones en depósito ABB y la liberación de las FAT de CCM 6 y 7 con
     su póliza de caución. Nuevo PA-24.
Cambios de la Rev13 respecto de la Rev12:
  1) HARG (HIMA ARGENTINA): AESA informa que la orden de compra no sale esta semana
     sino la siguiente. Se adopta el 16-11-2026 y el corrimiento de las actividades
     propias pasa de 49 a 63 días corridos. EL CIERRE DEL CAMINO CRÍTICO SE MUEVE DEL
     10-05-2027 AL 24-05-2027.
  2) ABB PMS: se incorpora el informe de avance Nº 5 (E-2611027, 30-10-2026). Avance
     54% contra 54% previsto. El armado de tableros NO ARRANCÓ en octubre y pasa a
     noviembre en MEHCCO S.A.; el acopio quedó verificado al 100% el 22-10-26 con
     inspector de AESA y certificado. Nuevos PA-18, PA-20 y PA-21.
  3) ABB SALAS: se incorpora el informe de avance Nº 6 (R-2631036_A, 04-11-2026).
     Aprobada la ingeniería de detalle de TODOS los equipos para fabricación; la del
     shelter sigue con aprobación parcial. Acopio de auxiliares 100% y de UPS 98%.
     Fechas objetivo ratificadas: SE#3 23-04-27 y SE#4 25-03-27.
  4) Nueva previsión de FAT y nuevo PA-19 por la superposición del 30-11-2026.
Cambios respecto de Rev11:
  1) CAT MIRON — se incorpora el ACTA DE INSPECCIÓN IN-FC-CAT-19082-261021 del 21-10-2026
     (primera visita a planta, inspector Ing. Felice Corrao; por el proveedor Fernando
     Jelicich). Resultado: fase «proceso de fabricación», SIN NO CONFORMIDADES, provisión
     NO liberada y orden NO completa — como corresponde a una visita de seguimiento.
     Datos nuevos que aporta:
       · ORDEN DE COMPRA 4509019082 (en la Rev11 figuraba «no consignada»).
       · El alcance incluye además 3 LOTES DE REPUESTOS para 2 años de operación
         (ítems 10, 120 y 160) que no estaban en el cronograma ejecutivo.
       · Los 2 transformadores de 2.000 kVA 0,4/13,86 kV (OT 5212) son ELEVADORES EN
         BAÑO DE ACEITE; los otros 11 son secos cabinados. Cambia los requisitos de
         conservación durante el almacenamiento (PA-10).
       · La fabricación de NÚCLEOS está TERCERIZADA en una empresa de Villa Martelli,
         todavía no inspeccionada (nuevo PA-17).
       · Las bobinas de los transformadores de distribución (1,6 / 2 / 2,5 MVA) están en
         stock permanente, lo que agiliza las OT 5209, 5210 y 5211.
       · Se verificó el acopio de foils de aluminio y resina bicomponente con certificados
         de calidad de origen (FeSi Legnano Teknoelectric · resina Krempel DMR 9230 RF).
       · Se adjunta el PLAN DE INSPECCIÓN Y ENSAYOS 5155-00-0022-VE-CA-PE-001 Rev.A, con
         14 puntos de retención obligatorios y 10 días de aviso previo. Reformula PA-09.
     El cronograma de fabricación adjunto es el mismo Rev.A ya incorporado en la Rev6: se
     compararon las barras y los porcentajes y son idénticos. NO hay cambios de fecha.
  2) PUNTOS DE ATENCIÓN: se suma PA-17 (subproveedor de núcleos sin inspeccionar) y se
     reformulan PA-09 (ya hay plan de ensayos, falta la fecha) y PA-10 (dos unidades en
     baño de aceite).
Cambios de la Rev11 respecto de Rev10:
  1) INAUCO — se adopta el cronograma de ingeniería y suministro
     5155-00-0029-VE-CA-PG-001 REV 0 «PARA CONSTRUCCIÓN» del 23-10-2026 (reemplaza la
     Rev A «Para aprobación» del 24-08-2026). OC AESA 4509023773, obra Inauco 129-008.
     NO HAY CORRIMIENTOS: todas las fechas de hito y la entrega se sostienen, y la
     duración total baja de 340 a 334 días. Lo que cambió:
       · La PRUEBA DE INTEGRACIÓN ABB/PMS EN BUENOS AIRES se ADELANTA CINCO MESES, del
         28-04/04-05-27 al 01 y 02-12-2026 (2 días). Cierra PA-03.
       · Aparece la PRE-iFAT INTERNA (16-02 → 23-03-27), que antes no existía, y el hito
         de LIBERACIÓN Y ENTREGA DE TABLEROS el 04-05-27 queda incorporado al cronograma.
       · El REQUISITO 0 se desdobla en tres órdenes de compra: MO+MAT (100%), SEGUROS
         (0%) y MO DE CAMPO (0%); las dos últimas están VENCIDAS desde el 28-07-26.
       · El REQUISITO 1 pasa de un hito único a cinco entregas escalonadas de ingeniería
         de AESA, dos de ellas vencidas e incompletas (66% y 50%).
       · El rack CPF-COM-SE3 YA NO FIGURA en el alcance de construcción: PA-06 se cierra.
       · Avance global declarado: 6%. Configuración base 11% (PLC/comms 12%, SCADA 12%).
  2) NUEVA HOJA «Comparativo entre provisiones»: entregas, avance, informes de avance,
     insumos de AESA pendientes y estado de la documentación de las ocho provisiones.
  3) PUNTOS DE ATENCIÓN: se suma PA-16 (insumos de AESA vencidos a Inauco), se CIERRA
     PA-03 y se CIERRA PA-06.
Cambios de la Rev10 respecto de Rev9:
  1) HPH (HIMA, Alemania) — se incorpora el SUPPLIER PROGRESS REPORT Nº 01
     (AC-PR-2026-002 Rev.3, emitido el 15-10-2026 por Frédéric Plounévez), período
     01-08-26 a 30-10-26, PO/NP 4509010341. Lo esencial:
       · LA FABRICACIÓN DE LOS TRES TABLEROS DE MARSHALLING ESTÁ COMPLETADA
         (CPF-ESD-MC-07A, CPF-PSS-MC-07A y CPF-PSS-MC-07B) y el material de la orden
         principal fue entregado. El plan preveía fabricar hasta el 06-11-26: hay unas
         3 semanas de adelanto.
       · La ENTREGA SE CONFIRMA el 15-12-2026, DAP Ezeiza AIRPORT, sin desvío respecto
         de la fecha contractual en ninguno de los tres tableros.
       · Ingeniería al 80%: no hay documentos vencidos ni devueltos con comentarios;
         quedan 7 documentos a emitir entre el 21 y el 30-10-26.
       · INSPECCIÓN de los tres tableros prevista para la SEMANA 44 o 45 (26-10 al
         08-11-26), más un "remote HW check" con fecha a definir.
       · Único pendiente imputado a AESA: la LETTER OF CREDIT de la orden ampliada, con
         vencimiento el 30-10-2026.
     Se corrige además el nombre del proveedor: HIMA Paul HILDEBRANDT GmbH (veníamos
     escribiendo "Paul Hilpert").
  2) PUNTOS DE ATENCIÓN: se suman PA-14 (Letter of Credit de la orden ampliada) y PA-15
     (el informe no reporta liberación, despacho ni plan de certificación). PA-01 se
     matiza: la entrega es en EZEIZA AEROPUERTO, lo que apunta a carga aérea.
Cambios de la Rev9 respecto de Rev8:
  1) ABB SALAS ELÉCTRICAS — se adopta el cronograma 5155-00-0009-VE-CO-PG-001 REV 0,
     "PARA CONSTRUCCIÓN", del 14-10-2026 (reemplaza la Rev A "Para aprobación").
     IMPORTANTE: se compararon las seis páginas del Gantt contra la emisión del 02-10-26
     y son IDÉNTICAS — mismas fechas y mismos porcentajes de avance. Lo que cambió es el
     ESTADO del documento: el cronograma deja de ser un documento para aprobación y pasa
     a ser la LÍNEA BASE PARA CONSTRUCCIÓN. No hay, por lo tanto, actualización de avance
     de octubre: los porcentajes siguen siendo los del corte de septiembre.
  2) HARG (HIMA Argentina) — la orden de compra SIGUE SIN COLOCARSE al 21-10-2026. Se fija
     la colocación de la OC el 01-11-2026 y se confirma el inicio de los trabajos el
     02-11-2026, primer día hábil siguiente. Con esa premisa las fechas de HARG NO se
     mueven respecto de la Rev8 (el corrimiento de 49 días ya suponía ese arranque), pero
     el margen se agotó: quedan 11 días para colocar la OC sin mover el plan.
     Se incorpora la COLOCACIÓN DE LA OC como hito propio de la provisión y una TABLA DE
     SENSIBILIDAD que muestra, día por día, qué pasa si la OC se corre más.
  3) PA-04 se reescribe con la situación al 21-10 y la sensibilidad.
Cambios de la Rev8 respecto de Rev7:
  1) ABB SALAS ELÉCTRICAS — se adopta el cronograma 5155-00-0009-VE-CO-PG-001_A del
     02-10-2026 y el INFORME DE AVANCE Nº 5 (R-2631036, 05-10-2026). Lo esencial:
       · Se incorporan las FECHAS CONTRACTUALES de entrega, que hasta ahora no teníamos:
         SE#3 contractual 14-05-27 contra objetivo 20/23-04-27 (21 días de margen) y
         SE#4 contractual 08-04-27 contra objetivo 25-03-27 (14 días de margen).
       · APROBADA la ingeniería de DETALLE de todos los EQUIPOS de ambas salas (CCM, MT,
         auxiliares, UPS/baterías y variadores). Queda pendiente la aprobación de la
         ingeniería de las SALAS propiamente dichas: PA-08 se acota a ese alcance.
       · Se incorpora la PREVISIÓN DE FECHAS Y LUGARES DE FAT por equipo: UPS en Santa Fe,
         TGMT y CCM en Sorocaba (Brasil), auxiliares en AMBA y las salas en Mendoza.
       · DUCTOS DE BARRAS: ABB informa que no pudieron diseñarse por falta de información
         sobre los gabinetes de los transformadores de MT y sus posiciones relativas; el
         diseño arrancó el 21-09-26. ABB evalúa plazo e IMPACTO ECONÓMICO y pide a AESA
         adecuar la fecha contractual de las posiciones 120, 130 y 140 de la OC
         45089944971 para evitar penalidades. El subproveedor EAE (Turquía) figura con
         fecha de entrega en origen "tbd". PA-07 se reescribe con esto.
  2) La hoja "Avance a SEP-2026" se amplía con el avance ponderado de los nueve paquetes
     de las salas, la previsión de FAT, las órdenes de compra a subproveedores y el estado
     de certificación de ambas OC.
  3) PUNTOS DE ATENCIÓN: se suma PA-13 (suministro de equipos de control de acceso, a
     cargo de AESA) y se refuerzan PA-07, PA-08 y PA-12.
Cambios de la Rev7 respecto de Rev6:
  1) ABB PMS — se adopta el cronograma 5155-00-0007-VE-CO-PG-001 SEP-2026 (REV 0, emitido
     01-10-2026) y el INFORME DE AVANCE Nº 4 (E-2611027, 30-09-2026). Lo esencial:
       · El ARMADO DE TABLEROS se corre 4 semanas: del 11-09 al 09-10-2026 (50 días
         hábiles). El fin de armado se mantiene el 17-12-26 y la ENTREGA EN SHELTER el
         17-02-27: ABB absorbió el corrimiento.
       · La GESTIÓN DE COMPRA DE MATERIALES pasa al 100%: switches de red, material S800
         y tableros. La recepción de materiales cerró en septiembre (100% real contra 70%
         previsto).
       · Las pruebas de maqueta integrada se desdoblan en dos: MAQUETA CPF1 (19-23/10/26)
         y MAQUETA CPF2 (30/11 → 03/12/26), esta última con INAUCO por la comunicación con
         el PCS. Queda así fijada la prueba de integración PCS↔PMS que en la Rev6 figuraba
         "a convenir" (PA-03).
       · Los procedimientos de FAT y SAT se corren unas 6 semanas (emisión Rev.A desde el
         19-10-26, aprobación de la Rev.0 el 11-12-26).
  2) NUEVA HOJA "Avance a SEP-2026": avance ponderado por especialidad del informe de ABB
     (53% real contra 44% previsto, +9 puntos), eventos cumplidos y próximos, temas
     pendientes, acuerdos del período y estado de certificación; más el avance declarado
     por cada proveedor en su propio cronograma.
  3) PUNTOS DE ATENCIÓN: se suman PA-11 (temas pendientes prioritarios que ABB reclama a
     AESA) y PA-12 (una sola FAT integral de 5 días frente a las dos ventanas de ensayos
     PMS del cronograma de salas). PA-03 baja a severidad BAJA: ya tiene fecha.
Cambios de la Rev6 respecto de Rev5:
  1) NUEVA PROVISIÓN — CAT MIRON · TRANSFORMADORES. Se incorpora el cronograma de
     fabricación 5155-00-0022-VE-CO-PG-001 / ACAL-00102-EMBR-TRSEC-PP-X-0001 Rev.A
     (emitido 01-09-2026, actualización del 29-09-2026): 13 transformadores en 5 órdenes
     de trabajo, con entregas escalonadas entre el 13-11 y el 11-12-2026.
       · OT 5209 — 4 × 2000 kVA 13,2/0,4 kV .......... entrega 13-11-26
       · OT 5210 — 2 × 1600 kVA 13,2/0,4 kV .......... entrega 13-11-26
       · OT 5212 — 2 × 2000 kVA 0,4/13,86 kV ......... entrega 27-11-26
       · OT 5213 — 3 × 500 kVA 0,38/0,48 kV .......... entrega 04-12-26
       · OT 5211 — 2 × 2500 kVA 13,2/6,9 kV .......... entrega 11-12-26
  2) PUNTOS DE ATENCIÓN: se suman PA-09 (las pruebas FAT de los transformadores NO están
     incluidas en el cronograma del proveedor y dependen de la agenda de un laboratorio
     externo) y PA-10 (los transformadores llegan 7 meses antes que los ductos de barras
     que los vinculan, lo que obliga a prever almacenamiento y conservación).
  3) Se incorpora la interfase CAT Miron → ABB Ductos de barras: el detalle de conexionado
     a transformador es insumo del diseño de los ductos.
Cambios de la Rev5 respecto de Rev4:
  1) ABB: se adopta la actualización del cronograma 5155-00-0009-VE-CO-PG-001_A del
     21-09-2026 (reemplaza la del 21-08-2026). 127 diferencias respecto de la versión
     anterior, detectadas comparando ambos PDF tarea por tarea. Lo esencial:
       · DUCTOS DE BARRAS: se atrasan 4 semanas. La entrega en sitio pasa del 10-06-27
         al 08-07-27 y se convierte en el hito más tardío de TODO el paquete. La causa es
         el corrimiento del insumo de AESA (layout de instalación + detalle de conexionado
         a trafo) del 29-08 al 18-09-26, que arrastró diseño, fabricación y traslado.
       · SALAS SE#3 y SE#4: los FREEZING POINTS de ingeniería se corren 2 semanas
         (básica 11-09 → 25-09-26 · detalle 05-10 → 13-10-26).
       · SE#3 (BT): la entrega EXW se ADELANTA del 23-04-27 al 20-04-27, con la FAT de
         sala del 23 al 30-03-27. La fabricación del shelter se atrasa 3 semanas.
       · SE#4 (MT): mantiene la entrega EXW del 25-03-27; la FAT en fábrica de origen de
         las celdas MT se corre al 26-11 / 03-12-26.
       · PMS: sin cambios (entrega en shelter 17-02-27).
  2) Se agregan los hitos de FABRICACIÓN DEL SHELTER en ambas salas y de APROBACIÓN DE
     DISEÑO en los ductos de barras, que pasaron a ser determinantes.
  3) PUNTOS DE ATENCIÓN: se suman PA-07 (atraso de los ductos de barras) y PA-08
     (freezing points de las salas corridos, el de ingeniería básica vence el 25-09-26).
Cambios de la Rev4 respecto de Rev3:
  1) INAUCO: se incorpora el cronograma de fabricación 5155-00-0029-VE-CA-PG-002 Rev.0
     (14-09-2026), con el detalle por tablero (CPF2-PCS-SC-07a y 07b, CPF-COM-07 y
     CPF-COM-SE3), sus PreFAT internos y liberación de pendientes, y las aclaraciones
     del pie del cronograma: Pre iFAT 10-02 → 26-03-27, FAT con el cliente 29-03 →
     22-04-27 y LIBERACIÓN DE TABLEROS el 04-05-27 (entrega en camión de AESA), que
     adelanta la entrega de Inauco respecto de la Rev3 (17-05-27).
  2) HARG (HIMA Argentina): al 23-09-2026 NO se colocó la orden de compra, por lo que el
     inicio de los trabajos se corre a principios de noviembre (02-11-2026). Se aplica un
     corrimiento de 49 días corridos a todas las actividades propias de HARG; los hitos
     que son insumo de HPH (ya contratada) NO se mueven.
  3) CAMINO CRÍTICO: recalculado. El cierre ya no lo marca Inauco sino HARG (10-05-27).
  4) PUNTOS DE ATENCIÓN: PA-01 y PA-02 se reformulan a la luz del corrimiento y se suman
     PA-04 (OC de HARG sin colocar) y PA-05 (superposición de la adecuación con la Pre
     iFAT de Inauco y cierre de HARG posterior a la liberación de tableros).
Corte de alcance: hasta la ENTREGA DE EQUIPOS / del alcance de cada provisión.
"""
import os
from datetime import date
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

GEN="/home/user/OWN-Daro-1/Constructibilidad/Análisis generados"
REV="Rev15"; FECHA="2026-12-26"; HOY=date(2026,12,26)
OC_HARG=date(2026,11,20)       # Rev14: OC COLOCADA el 20-11-2026
ACEPT_HARG=date(2026,11,25)    # Rev14: aceptación del proveedor el 25-11-2026
SHIFT_HARG=72   # días corridos de corrimiento real (14-09-26 -> 25-11-26, anclado en la aceptación)
D=lambda y,m,d: date(y,m,d)
from datetime import timedelta
SH=lambda d: d+timedelta(SHIFT_HARG)   # corrimiento de las actividades propias de HARG

# (hito, inicio, fin, crítico, observación, es_acopio)
PROV=[
 ("ABB — Sala Eléctrica SE#3 (BT)","ABB","C62828",[
  ("Inicio de contrato — Recepción de OC",D(2026,5,8),D(2026,5,8),0,"OC 45089944971 — pólizas aprobadas. Cronograma REV 0 «Para construcción» del 14-10-26",0),
  ("Kick-off Meeting (KOM) técnico",D(2026,5,15),D(2026,5,18),0,"",0),
  ("Confirmación de layout de sala y equipamiento",D(2026,5,18),D(2026,5,20),0,"Insumo AESA",0),
  ("Emisión de ingeniería básica",D(2026,5,20),D(2026,9,11),0,"100%",0),
  ("Aprobación de ingeniería básica",D(2026,9,11),D(2026,9,25),0,"APROBACIÓN PARCIAL al 10-12-26 (informe Nº7): TERCER MES CONSECUTIVO con nuevos comentarios en sucesivas revisiones que impiden la aprobación final. ABB la reclama como acción de AESA para diciembre",0),
  ("FREEZING POINT — ingeniería básica",D(2026,9,25),D(2026,9,25),1,"VENCIDO HACE 11 SEMANAS. Sólo alcanza a la SALA: la ingeniería de todos los EQUIPOS quedó aprobada en octubre y los equipos ya están fabricados y con FAT aprobadas",0),
  ("Emisión de ingeniería de detalle",D(2026,5,22),D(2026,9,29),0,"95%",0),
  ("Aprobación de ingeniería de detalle — EQUIPOS",D(2026,9,1),D(2026,10,31),0,"APROBADA EN REVISIÓN NUMÉRICA PARA FABRICACIÓN: CCM, auxiliares, UPS/baterías y variadores BT. Confirmado por los resultados del informe Nº7 (equipos fabricados y con FAT aprobadas)",0),
  ("Aprobación de ingeniería de detalle — SALA",D(2026,9,29),D(2026,10,13),0,"APROBACIÓN PARCIAL — ABB la vuelve a declarar pendiente en el informe Nº7 y la incluye entre los pendientes prioritarios como acción requerida de AESA para diciembre. VENCIDA hace 2 meses, con la SALA 3 YA EN FABRICACIÓN",0),
  ("FREEZING POINT — ingeniería de detalle",D(2026,10,13),D(2026,10,13),1,"VENCIDO — ABB lo repite como factor potencial de retraso por tercer mes y pide no generar nuevos comentarios sobre documentos ya emitidos para fabricación. La sala 3 arrancó el corte de perfiles sin este punto cerrado — PA-08",0),
  ("ACOPIO — Inicio de compra de materiales",D(2026,5,19),D(2026,5,19),0,"Compra y acopio sala BT",1),
  ("ACOPIO — Materiales de los CCM (críticos y secundarios)",D(2026,6,19),D(2026,10,20),0,"100% al cierre de noviembre (informe Nº7, peso 53%). CUMPLIDO",1),
  ("ACOPIO — Rectificadores / UPS / baterías",D(2026,6,9),D(2026,10,12),0,"100% al cierre de noviembre (informe Nº7). El sistema quedó FABRICADO y con FAT realizada el 18-20/11 en Santa Fe, con observaciones abiertas — PA-22",1),
  ("ACOPIO — Tableros auxiliares",D(2026,7,22),D(2026,10,30),0,"100% — acopio COMPLETO. Fabricación al 60% en noviembre y cierre previsto en diciembre, con FAT el 15-16/12 en AMBA (informe Nº7)",1),
  ("ACOPIO DE MATERIALES COMPLETO",D(2026,12,10),D(2026,12,10),1,"Cierre de acopio de la sala BT. Recepción de materiales del SHELTER al 60% en noviembre y 70% previsto en diciembre: es el acopio que va más atrasado del paquete",1),
  ("Inicio de fabricación en fábrica de origen",D(2026,10,6),D(2026,10,6),0,"CUMPLIDO — CCM-005 FABRICADO con FAT aprobada · CCM-006 fabricado y en ensayos internos · CCM-007 en proceso final de fabricación (informe Nº7)",0),
  ("Fabricación de tableros en fábrica de origen",D(2026,10,6),D(2026,12,11),1,"CCM: 005 y 006 FABRICADOS, 007 en proceso final (Sorocaba) · UPS/baterías FABRICADO (Santa Fe) · auxiliares al 60%, cierre en diciembre (AMBA)",0),
  ("Ensayos internos en fábrica de origen",D(2026,10,26),D(2026,12,3),0,"Previos a la FAT",0),
  ("FAT EN FÁBRICA DE ORIGEN — equipos",D(2026,11,18),D(2026,12,16),1,"EN CURSO · UPS/baterías 18-20/11 Santa Fe: REALIZADA, «aprobada con comentarios» y observaciones en proceso de resolución (PA-22) · CCM 30/11-12/12 Sorocaba: CCM-005 APROBADA, 006 y 007 programadas · auxiliares 15-16/12 AMBA: pendiente",0),
  ("Adecuación y despacho de fábrica de origen",D(2026,11,27),D(2026,12,17),1,"Condición EXW en origen",0),
  ("Entrega en Shelterista (Mendoza)",D(2026,11,26),D(2027,1,10),1,"Arribo escalonado: rectif./UPS 26-30/11 · aux. 21-28/12 · drives 23-29/12 · CCM 23/12-10/01",0),
  ("Fabricación del shelter (base, estructura, revestimiento, pintura, inst. eléctrica)",D(2026,11,23),D(2027,3,5),1,"Shelterista Bottino — INICIADA: etapa temprana, corte de perfiles estructurales (informe Nº7). ARRANCÓ SIN LA INGENIERÍA CONSTRUCTIVA APROBADA — PA-08. Inspección de avance prevista para diciembre",0),
  ("Montaje e integración de equipos en sala",D(2027,2,26),D(2027,3,17),0,"Shelterista",0),
  ("Interconexión de equipos",D(2027,3,9),D(2027,3,23),0,"",0),
  ("FAT SALA ELÉCTRICA (shelter completo)",D(2027,3,29),D(2027,4,2),1,"Mendoza · ratificada por tercer informe consecutivo (Nº7). Protocolos FAT de la sala 3 ya APROBADOS (5155-00-0009-VE-CA-IN-001) y PIE de la sala 3 aprobado",0),
  ("Ensayos PMS en sala (INTERFASE — contrato PMS)",D(2027,3,30),D(2027,4,6),0,"Alcance del contrato PMS",0),
  ("Desconexión, embalaje y despacho",D(2027,4,7),D(2027,4,23),1,"",0),
  ("DESPACHO / ENTREGA EXW",D(2027,4,23),D(2027,4,23),1,"HITO FINAL — fecha objetivo RATIFICADA por ABB por tercer informe consecutivo (Nº7, 10-12-26). Fecha CONTRACTUAL 14-05-27: 21 días de mejora",0),
 ]),
 ("ABB — Sala Eléctrica SE#4 (MT)","ABB","AD1457",[
  ("Inicio de contrato — Recepción de OC",D(2026,5,8),D(2026,5,8),0,"OC 45089944973 — pólizas aprobadas. Cronograma REV 0 «Para construcción» del 14-10-26",0),
  ("Kick-off Meeting (KOM) técnico",D(2026,5,15),D(2026,5,18),0,"",0),
  ("Confirmación de layout de sala y equipamiento",D(2026,5,18),D(2026,5,20),0,"Insumo AESA",0),
  ("Emisión de ingeniería básica",D(2026,5,20),D(2026,9,11),0,"100%",0),
  ("Aprobación de ingeniería básica",D(2026,9,11),D(2026,9,25),0,"APROBACIÓN PARCIAL al 10-12-26 (informe Nº7): TERCER MES CONSECUTIVO con nuevos comentarios en sucesivas revisiones que impiden la aprobación final. ABB la reclama como acción de AESA para diciembre",0),
  ("FREEZING POINT — ingeniería básica",D(2026,9,25),D(2026,9,25),1,"VENCIDO HACE 11 SEMANAS. Sólo alcanza a la SALA: la ingeniería de todos los EQUIPOS quedó aprobada en octubre y los equipos ya están fabricados y con FAT aprobadas",0),
  ("Emisión de ingeniería de detalle",D(2026,5,22),D(2026,9,29),0,"95%",0),
  ("Aprobación de ingeniería de detalle — EQUIPOS",D(2026,9,1),D(2026,10,31),0,"APROBADA EN REVISIÓN NUMÉRICA PARA FABRICACIÓN: tableros MT, auxiliares y variadores MT. Confirmado por los resultados del informe Nº7 (TGMT fabricados y con FAT aprobada)",0),
  ("Aprobación de ingeniería de detalle — SALA",D(2026,9,29),D(2026,10,13),0,"APROBACIÓN PARCIAL — ABB la vuelve a declarar pendiente en el informe Nº7 y la incluye entre los pendientes prioritarios como acción requerida de AESA para diciembre. VENCIDA hace 2 meses, con la SALA 3 YA EN FABRICACIÓN",0),
  ("FREEZING POINT — ingeniería de detalle",D(2026,10,13),D(2026,10,13),1,"VENCIDO — ABB lo repite como factor potencial de retraso por tercer mes y pide no generar nuevos comentarios sobre documentos ya emitidos para fabricación. La sala 3 arrancó el corte de perfiles sin este punto cerrado — PA-08",0),
  ("ACOPIO — Inicio de compra de materiales",D(2026,5,19),D(2026,5,19),0,"Compra y acopio sala MT",1),
  ("ACOPIO — Celdas MT (materiales principales y secundarios)",D(2026,6,22),D(2026,10,30),1,"100% al cierre de noviembre (informe Nº7). Los dos tableros TGMT quedaron fabricados y con FAT aprobada",1),
  ("ACOPIO — Variadores MT (China) y BT (Finlandia)",D(2026,8,18),D(2026,9,30),0,"Fabricación y ensayos FINALIZADOS. Entrega en origen cumplida el 06-11-26 en ambos; TRANSPORTE MARÍTIMO al 80% en noviembre y 100% previsto en diciembre (informe Nº7)",1),
  ("ACOPIO — Tableros auxiliares",D(2026,7,22),D(2026,10,30),0,"100% — acopio COMPLETO. Fabricación al 60% en noviembre y cierre previsto en diciembre, con FAT el 15-16/12 en AMBA (informe Nº7)",1),
  ("ACOPIO DE MATERIALES COMPLETO",D(2026,12,10),D(2026,12,10),1,"Cierre de acopio de la sala MT. Recepción de materiales del SHELTER al 50% en noviembre y 60% previsto en diciembre",1),
  ("Inicio de fabricación en fábrica de origen",D(2026,10,8),D(2026,10,8),0,"CUMPLIDO — TGMT-001 y TGMT-002 FABRICADOS con FAT APROBADA (informe Nº7). La especialidad Fabricación de la MT pasó del 25% al 100% en el mes",0),
  ("Fabricación de tableros y celdas en fábrica de origen",D(2026,10,8),D(2026,12,11),1,"Celdas MT 102-TGMT-001 y 002 FABRICADAS (Sorocaba) · auxiliares al 60%, cierre en diciembre (AMBA)",0),
  ("Ensayos internos en fábrica de origen",D(2026,11,17),D(2026,11,26),0,"Previos a la FAT",0),
  ("FAT EN FÁBRICA DE ORIGEN — equipos",D(2026,11,30),D(2026,12,16),1,"TGMT 30/11-04/12 Sorocaba: REALIZADA Y APROBADA para los dos tableros · auxiliares 15-16/12 AMBA: pendiente. Habilita la certificación de USD 258.070,81 (proforma enviada a AESA)",0),
  ("Despacho de fábrica de origen (celdas MT y tableros)",D(2026,12,4),D(2026,12,21),1,"Acond./embalaje 04-10/12 · FCA 10-14/12",0),
  ("Entrega en Shelterista (Mendoza)",D(2026,12,28),D(2027,1,6),1,"Arribo escalonado: aux. 21-28/12 · drives 23-30/12 · celdas 04-06/01",0),
  ("Fabricación del shelter (base, estructura, revestimiento, pintura, inst. eléctrica)",D(2026,10,6),D(2027,1,29),1,"Shelterista Bottino — EN PROCESO DE FABRICACIÓN (informe Nº7), 40% en noviembre y 65% previsto en diciembre. Sin la ingeniería constructiva aprobada — PA-08",0),
  ("Montaje e integración de equipos en sala",D(2027,1,29),D(2027,2,19),0,"Shelterista",0),
  ("Interconexión de equipos",D(2027,2,17),D(2027,2,23),0,"",0),
  ("FAT SALA ELÉCTRICA (shelter completo)",D(2027,2,22),D(2027,2,26),1,"Mendoza · ratificada en el informe Nº7. Protocolos FAT de la sala 4 APROBADOS; el PIE de la sala 4 quedó «aceptado con comentarios»",0),
  ("Ensayos PMS en sala (INTERFASE — contrato PMS)",D(2027,3,3),D(2027,3,9),0,"Alcance del contrato PMS",0),
  ("Desconexión, embalaje y despacho",D(2027,3,10),D(2027,3,25),1,"",0),
  ("DESPACHO / ENTREGA EXW",D(2027,3,25),D(2027,3,25),1,"HITO FINAL — objetivo ABB RATIFICADO en el informe Nº7. Fecha CONTRACTUAL 08-04-27: 14 días de margen",0),
 ]),
 ("ABB — Ductos de barras","ABB","795548",[
  ("Inicio de contrato — Recepción de OC",D(2026,5,8),D(2026,5,8),0,"Mismo contrato ABB (alcance separado)",0),
  ("Emisión layout instalación + detalle conexionado trafo",D(2026,7,20),D(2026,9,18),1,"INSUMO AESA — se corrió del 29-08 al 18-09-26 y arrastró todo el bloque",0),
  ("FREEZING POINT — inicio de diseño",D(2026,9,18),D(2026,9,18),1,"CORRIDO 20 días (antes 29-08-26)",0),
  ("Diseño de ductos de barras",D(2026,9,18),D(2026,12,14),1,"80% al cierre de noviembre y 100% previsto en diciembre (informe Nº7). Diseño 3D avanzado: se definen tramos, soportes y piezas de acople. INGENIERÍA BÁSICA EMITIDA PARA APROBACIÓN DE AESA",0),
  ("Aprobación de diseño",D(2026,12,14),D(2026,12,30),0,"ACCIÓN REQUERIDA DE AESA EN DICIEMBRE (informe Nº7): aprobar la ingeniería básica de los ductos y confirmar el diseño de la conexión con los transformadores provistos por Miron y la soportería en el exterior de la sala — PA-07",0),
  ("FREEZING POINT — cierre de diseño",D(2026,12,30),D(2026,12,30),1,"CORRIDO 26 días (antes 04-12-26) — habilita fabricación",0),
  ("ACOPIO / fabricación de ductos de barras",D(2026,12,30),D(2027,4,9),1,"100 días corridos (acopio integrado a fabricación)",1),
  ("FCA fábrica de origen",D(2027,4,9),D(2027,4,16),1,"Puesta a disposición en origen",0),
  ("Traslado internacional + aduana",D(2027,4,16),D(2027,7,5),1,"80 días corridos — tramo más largo",0),
  ("ENTREGA DE EQUIPOS EN SITIO",D(2027,7,5),D(2027,7,8),1,"HITO FINAL — la entrega más tardía del paquete. PLAZO SIN CONFIRMAR: ABB reitera por TERCER MES el pedido de adecuar la fecha contractual de las posiciones 120/130/140 de la OC 45089944971, sin respuesta de AESA desde el 05-10-26, y sigue evaluando el impacto económico. El subproveedor EAE (Turquía) sigue sin fecha de entrega en origen",0),
 ]),
 ("CAT Miron — Transformadores (13 unidades)","CAT Miron","33691E",[
  ("Recepción de la orden de compra 4509019082",D(2026,7,13),D(2026,7,13),0,"Obra 5155 · la FECHA de la OC no consta; se toma el inicio de ingeniería",0),
  ("Ingeniería — cálculo y diseño (5 órdenes de trabajo)",D(2026,7,13),D(2026,8,21),0,"15 días hábiles por OT — 100% en las 5 OT",0),
  ("Ingeniería — proyecto de ingeniería en detalle",D(2026,7,27),D(2026,9,4),1,"15 días hábiles por OT — 100% salvo OT 5211 (75%); insumo del detalle de conexionado a trafo",0),
  ("ACOPIO — Conductores BT/MT (foils de aluminio)",D(2026,7,27),D(2026,9,25),1,"30 días hábiles por OT · acopio VERIFICADO en inspección con certificados de origen",1),
  ("Emisión del Plan de Inspección y Ensayos (PIE) Rev.A",D(2026,9,1),D(2026,9,1),1,"5155-00-0022-VE-CA-PE-001 · 14 puntos de retención con 10 días de aviso",0),
  ("ACOPIO — Materiales gruesos (gabinetes y resina bicomponente)",D(2026,8,3),D(2026,10,16),1,"45 días hábiles por OT · resina Krempel DMR 9230 RF lote 019/26 aprobada",1),
  ("ACOPIO DE MATERIALES COMPLETO",D(2026,10,16),D(2026,10,16),1,"Cierre del acopio de la última OT (5211)",1),
  ("Fabricación de núcleos — TERCERIZADA (Villa Martelli)",D(2026,9,7),D(2026,11,6),1,"Corte de FeSi y conformado de núcleos ventana fuera de la planta de CAT. La ventana de inspección se cerró el 06-11-26 SIN que se visitara el taller: el subproveedor queda sin inspeccionar en toda la provisión — PA-17",0),
  ("Fabricación — bobinado BT/MT",D(2026,9,7),D(2026,11,27),1,"40 días hábiles por OT · bobinas de 1,6/2/2,5 MVA en STOCK PERMANENTE: agiliza OT 5209, 5210 y 5211",0),
  ("INSPECCIÓN Nº 1 EN PLANTA CAT",D(2026,10,21),D(2026,10,21),1,"Acta IN-FC-CAT-19082-261021 · SIN no conformidades · provisión NO liberada (visita de seguimiento)",0),
  ("Fabricación — montaje final y montaje de gabinete",D(2026,11,2),D(2026,12,4),1,"3 + 5 días hábiles por OT · 11 unidades secas cabinadas",0),
  ("Ensayos internos de laboratorio",D(2026,11,2),D(2026,12,4),1,"2 días hábiles por OT — NO incluyen las pruebas con testigo del cliente",0),
  ("FAT PARCIAL SOLICITADA POR EL PROVEEDOR",D(2026,12,2),D(2026,12,2),1,"CAT solicitó el 02-12-2026 una FAT PARCIAL: convoca los puntos de retención sólo de una parte de las unidades. Da fecha a parte del PIE pero deja el resto sin convocar y confirma la liberación por lotes — PA-23",0),
  ("ENSAYOS CON PUNTO DE RETENCIÓN — RESTO DEL ALCANCE",D(2026,12,2),D(2026,12,11),1,"PIE Rev.A: 14 puntos de retención con 10 días de aviso (9 ensayos eléctricos + control dimensional + preparación para despacho + protocolos). Las unidades NO incluidas en la FAT parcial del 02-12 siguen SIN FECHA — PA-09 / PA-23",0),
  ("Acondicionamiento y carga — OT 5209 (4×2000 kVA) y OT 5210 (2×1600 kVA)",D(2026,11,9),D(2026,11,13),1,"Máquinas 3489-3492 y 3493-3494",0),
  ("ENTREGA lote 1 — OT 5209 (4 un.) + OT 5210 (2 un.)",D(2026,11,13),D(2026,11,13),1,"6 transformadores secos cabinados 13,2/0,4 kV",0),
  ("Acondicionamiento y carga — OT 5212 (2×2000 kVA elevadores)",D(2026,11,23),D(2026,11,27),1,"Máquinas 3497-3498 · EN BAÑO DE ACEITE",0),
  ("ENTREGA lote 2 — OT 5212 (2 un.) EN BAÑO DE ACEITE",D(2026,11,27),D(2026,11,27),1,"2 elevadores 0,4/13,86 kV YND11 — conservación distinta a los secos",0),
  ("Acondicionamiento y carga — OT 5213 (3×500 kVA)",D(2026,11,30),D(2026,12,4),1,"Máquinas A7546-A7548",0),
  ("ENTREGA lote 3 — OT 5213 (3 un.)",D(2026,12,4),D(2026,12,4),1,"3 transformadores secos cabinados 0,38/0,48 kV",0),
  ("Acondicionamiento y carga — OT 5211 (2×2500 kVA)",D(2026,12,7),D(2026,12,11),1,"Máquinas 3495-3496",0),
  ("ENTREGA FINAL — OT 5211 (2 un.) · cierre de la provisión",D(2026,12,11),D(2026,12,11),1,"HITO FINAL — 2 secos cabinados 13,2/6,9 kV. Completa 13 transformadores + 3 lotes de repuestos para 2 años. La FAT parcial del 02-12 indica que la liberación es por lotes: confirmar con Calidad qué unidades quedaron liberadas y cuáles no — PA-23",0),
  ("CONFIRMACIÓN DE RECEPCIÓN DE LOS 4 LOTES",D(2026,12,11),D(2026,12,11),1,"PENDIENTE DE VERIFICAR al 11-12-26: el cronograma del proveedor compromete las entregas el 13-11, 27-11, 04-12 y 11-12-26, pero no hay acta ni remito incorporado al expediente para ninguno de los cuatro lotes",0),
 ]),
 ("ABB — PMS (Power Management System)","ABB","EF6C00",[
  ("Inicio de contrato — Recepción / aceptación OC",D(2026,5,8),D(2026,5,11),0,"OC 4508945953 — 100%",0),
  ("Kick-off Meeting (KOM) y planificación detallada",D(2026,5,22),D(2026,6,5),0,"100%",0),
  ("Emisión de ingeniería básica (documentación para aprobación)",D(2026,6,8),D(2026,7,31),0,"100% · Hito cert. 10% el 31-07-26",0),
  ("Aprobación de ingeniería básica (AESA)",D(2026,7,6),D(2026,8,14),0,"100% · Hito cert. 10% el 14-08-26",0),
  ("Emisión de ingeniería Rev.0",D(2026,7,20),D(2026,8,28),0,"100%",0),
  ("Aprobación ingeniería Rev.0 — FREEZING POINT",D(2026,8,3),D(2026,9,11),1,"100% — cierra ingeniería",0),
  ("ACOPIO — Inicio de compra de materiales",D(2026,5,22),D(2026,5,22),0,"Switches de red, S800, tableros",1),
  ("ACOPIO — Material S800 y tableros",D(2026,5,22),D(2026,10,8),0,"100% — verificado en stock ABB/DHL el 22-10-26",1),
  ("ACOPIO — Switches de red",D(2026,5,22),D(2026,10,22),1,"100% — verificado en stock ABB/DHL el 22-10-26 con inspector de AESA (era el ítem de mayor plazo)",1),
  ("Configuración / programación del sistema",D(2026,8,17),D(2026,12,11),1,"25% REAL en noviembre contra 0% previsto (informe Nº6, peso 10%): arrancó ADELANTADA. Previsión 50% en diciembre. Sigue requiriendo los mapas pendientes de AESA, que van por su TERCER MES — PA-11",0),
  ("INSPECCIÓN DE ACOPIO EN STOCK ABB/DHL (witness AESA)",D(2026,10,22),D(2026,10,22),1,"Acta IN-SAV-ABB-45953-261022 — se corroboró el 100% de los materiales necesarios para el proyecto",1),
  ("INICIO DE ARMADO DE TABLEROS",D(2026,11,2),D(2026,11,2),1,"ARRANCÓ EN NOVIEMBRE en MEHCCO S.A. (San Martín, Bs.As.) — informe Nº6. PERO la única actividad declarada es la PLATINA a utilizarse en la maqueta del 16-12: los tableros de SE#3 y SE#4 figuran en «continuar con el armado» sin avance físico reportado — PA-18",0),
  ("Pruebas de Maqueta Integrada PMS/CCM/PCS — CPF1",D(2026,10,19),D(2026,10,23),0,"Ni el informe Nº5 ni el Nº6 registran su ejecución: dos meses sin confirmación. La maqueta de CPF1 es la base física de la prueba del 16-12 — confirmar con ABB",0),
  ("Emisión de procedimientos de FAT y SAT (Rev.A)",D(2026,12,1),D(2026,12,30),0,"SEGUNDA POSTERGACIÓN CONSECUTIVA — el informe Nº6 vuelve a ubicar el desarrollo de los protocolos y registros de FAT y SAT en los «eventos del próximo mes», igual que el Nº5. Acumula 2 meses de corrimiento sobre la Rev12 (19-30/10-26) — PA-21",0),
  ("Aprobación de procedimientos FAT / SAT Rev.A (AESA)",D(2027,1,4),D(2027,1,15),0,"Corrida 5 semanas por el arrastre de la emisión; cae después del receso de fin de año",0),
  ("Configuración de variables de comunicación y lógicas del sistema",D(2026,11,2),D(2026,12,31),1,"IEC61850 / PROFINET / MODBUS — EN CURSO (especialidad Configuración al 25% en noviembre). Sigue requiriendo los mapas de señales que AESA debe a ABB desde septiembre — PA-11",0),
  ("ACOPIO DE MATERIALES COMPLETO",D(2026,10,22),D(2026,10,22),1,"CUMPLIDO Y VERIFICADO el 22-10-26 con inspector de AESA. Hito de certificación C-2 (25%, USD 220.055,72) realizado en oct-26. En noviembre NO hubo certificaciones, en línea con el plan acordado (C-3 sin monto)",1),
  ("Emisión de procedimientos de FAT y SAT Rev.0",D(2027,1,18),D(2027,1,27),0,"Arrastrada por la segunda postergación de la Rev.A: quedaría emitida DESPUÉS de la fecha prevista para la FAT — PA-21",0),
  ("Pruebas de Maqueta Integrada PMS/CCM/PCS — CPF2 (integración con PCS Inauco)",D(2026,12,16),D(2026,12,17),1,"REPROGRAMADA al 16-12-2026, 2 días (informe Nº6; la Rev13 la ubicaba el 30-11/01-12). Maqueta de CPF1 + cubicles de UMC de CPF2 · ABB/AESA/PPSA + INAUCO. Con el cambio DESAPARECE la colisión de witness del 30-11: PA-19 se cierra. ABB fabrica la platina específicamente para esta prueba",0),
  ("Aprobación de procedimientos FAT / SAT Rev.0 (AESA)",D(2027,1,28),D(2027,2,10),0,"Quedaría aprobada DESPUÉS de la FAT prevista para el 25-29/01/27: el protocolo llegaría tarde al ensayo que debe gobernar — PA-21",0),
  ("FIN DE ARMADO DE TABLEROS",D(2026,12,17),D(2026,12,17),1,"ABB sostiene la fecha a 4 días hábiles de cumplirse, con la especialidad Fabricación al 25% y sólo la platina de la maqueta declarada como actividad física. El pronóstico del propio informe Nº6 para diciembre es 75%, no 100%: la fecha NO SE SOSTIENE — PA-18",0),
  ("Pruebas internas (pre-FAT) de tableros y sistema",D(2026,12,18),D(2027,1,7),0,"15 días hábiles",0),
  ("FAT Tableros + Sistema",D(2027,1,25),D(2027,1,29),1,"Hito cert. 20% · witness AESA. Con el armado al 75% previsto a fin de diciembre y los procedimientos sin emitir, la ventana de enero es poco probable. El plan de certificación acordado ya ubica el hito «contra finalización de la FAT» en feb-27 — PA-18 / PA-21",0),
  ("Ajustes post-FAT / liberación",D(2027,2,1),D(2027,2,3),0,"",0),
  ("Despachos",D(2027,2,4),D(2027,2,17),1,"",0),
  ("ENTREGA DE EQUIPAMIENTO EN SHELTER",D(2027,2,17),D(2027,2,17),1,"HITO FINAL — cert. 30%. EN RIESGO por el arrastre del armado: el plan de certificación acordado (abr-26) ubica «contra entrega de equipos» en mar-27, un mes después. Fuera del corte: FAT INTEGRAL del shelter en planta shelterista (5 días acordados, protocolo aún sin emitir) y DataBook",0),
 ]),
 ("Inauco — PCS / SCADA / Comunicaciones","Inauco","1565C0",[
  ("Inicio del proyecto — Recepción de OC de MO + MATERIALES (AESA)",D(2026,7,28),D(2026,7,28),0,"OC AESA 4509023773 (materiales, USD 439.776) y 4900122132 (servicios, USD 452.515) · obra Inauco 129-008 — REQ 0A, 100%",0),
  ("Recepción de OC de SEGUROS (AESA)",D(2026,7,28),D(2026,7,28),0,"NO FIGURA entre los pendientes del informe Nº1: el único pendiente de OC que Inauco declara es la mano de obra de campo. Confirmar con Suministros si quedó resuelta o si salió del alcance",0),
  ("Recepción de OC de MANO DE OBRA DE CAMPO (AESA)",D(2026,7,28),D(2027,5,18),1,"REQ 0C — PENDIENTE DE EMISIÓN. El informe Nº1 fija la fecha límite en el inicio de las tareas en yacimiento: 18-05-2027 — PA-16",0),
  ("REQ 1 — Recepción de ingeniería de AESA (5 entregas escalonadas)",D(2026,8,14),D(2026,12,26),1,"PARCIAL. Pendientes al 21-12-26: filosofía de operación de CPF2, databook de vendors, documentación de HIMA (tabla Modbus y configuración) y listado de alarmas de SCADA. Reclamados formalmente el 10-12-2026 — PA-16",0),
  ("Emisión de ingeniería Rev.A — documentos de tableros",D(2026,8,24),D(2026,10,16),0,"COMPLETADA. 83 revisiones de 38 documentos en 13 envíos (TR-0000 a TR-0013) entre el 21-08 y el 20-11-26; promedio de 2,2 revisiones por documento",0),
  ("Emisión de procedimientos de FAT y SAT de tableros (Rev.0)",D(2026,11,6),D(2026,11,6),0,"CUMPLIDO CON ADELANTO: 9 procedimientos emitidos el 06-11-26, una semana antes de lo previsto (13-11). Los FAT de 7A, 7B y COM-07 están aprobados por AESA",0),
  ("Emisión de ingeniería Rev.0 — INGENIERÍA PARA CONSTRUCCIÓN (7A, 7B y COM-07)",D(2026,9,21),D(2026,11,20),0,"CUMPLIDO EN FECHA — emitida el 20-11-2026. 36 de 38 documentos en Rev.0 o superior (95%); los 2 restantes (CA-PR-013 y CA-PR-014) en revisión de AESA",0),
  ("REQ 3 — FREEZING POINT: aprobación de ingeniería para construcción",D(2026,11,19),D(2026,12,14),1,"CUMPLIDO CON 3 SEMANAS DE ATRASO DE AESA: aprobada con observaciones menores entre el 9 y el 11-12-2026 y devuelta el 14-12 (VE-TE-TR-0028). 36 documentos aprobados: 23 APR, 12 AOM y 1 ACO",0),
  ("ACOPIO — REQ 6: Recepción de HW (materiales críticos)",D(2026,11,26),D(2026,11,26),1,"CUMPLIDO EN PLAZO — ControlLogix 1756, interfaces 1492 y switches Stratix. INSPECCIONADO POR AESA en la base de Neuquén el 27-11-2026, resultado SATISFACTORIO (remitos 1-5730/5732/5736/5737/5738)",1),
  ("Entrega de repuestos mínimos recomendados (SC-7) en Base Operativa Centenario",D(2026,11,26),D(2026,12,4),0,"ENTREGADOS el 04-12-2026, recibidos por A-Evangelista S.A. (remitos 1-5758 y 1-5759). Certificados al 100%. Ocho días después de lo previsto, a la espera de que AESA confirmara el lugar de recepción",1),
  ("INICIO DE CONSTRUCCIÓN DE TABLEROS",D(2026,11,27),D(2026,11,27),1,"EN CURSO — completadas en los tres tableros las actividades «Estudio y revisión de ingeniería» y «Recepción y verificación de materiales». En el CPF-COM-07, ADELANTADAS respecto del 22 y 25-01-2027 previstos",0),
  ("Pruebas de integración con ABB (PMS) en Buenos Aires",D(2027,1,4),D(2027,2,26),1,"REPROGRAMADAS POR AESA a enero o febrero de 2027, SIN FECHA. Estaban previstas para el 01-02/12/26 y ABB las había movido al 16-12: NO SE HICIERON. Requieren la tabla Modbus del PMS antes del 31-12-26 — PA-03 REABIERTO",0),
  ("FREEZING POINT DE CONFIGURACIÓN (16 semanas antes de la iFAT)",D(2026,12,7),D(2026,12,7),1,"VENCIDO. Criterio de la propia oferta de Inauco. Al 21-12-26 faltan la filosofía de operación, el databook de vendors, la documentación de HIMA y el listado de alarmas — PA-16",0),
  ("Fabricación tablero CPF2-PCS-SC-07b (PCS + marshalling · 2 gabinetes)",D(2026,12,1),D(2027,1,29),1,"30 DÍAS HÁBILES según el informe Nº1 (antes 20 días). Con arranque efectivo a mediados de diciembre cae a fines de enero de 2027",0),
  ("Fabricación tablero CPF2-PCS-SC-07a (PCS + marshalling · 3 gabinetes)",D(2026,12,1),D(2027,2,16),1,"40 DÍAS HÁBILES según el informe Nº1 (antes 30 días). CERO HOLGURA: para llegar al cierre de construcción del 16-02-2027 tuvo que arrancar el 14-12-26 a más tardar; el informe no consigna la fecha real de inicio — PA-25",0),
  ("PreFAT interno y liberación de pendientes — tablero 07b",D(2027,2,1),D(2027,2,10),0,"3 días de PreFAT + 5 de pendientes",0),
  ("PreFAT interno y liberación de pendientes — tablero 07a",D(2027,2,17),D(2027,2,26),0,"3 días de PreFAT + 5 de pendientes · se desplaza más allá del cierre de construcción",0),
  ("Fabricación rack de comunicaciones CPF-COM-07",D(2027,1,22),D(2027,2,3),0,"Los racks CPF-COM-SE3 y CPF-COM-SE4 SE ENTREGAN SIN CABLEAR porque no serán instalados (informe Nº1) — cierra definitivamente PA-06",0),
  ("REQ 2 — Recepción tableros HIMA en base Inauco (insumo HPH)",D(2027,1,25),D(2027,1,25),1,"Apertura, inspección y desconsolidación conjunta AESA/HIMA/PPSA/Inauco acordada para la semana del 18-01-2027 (KOM técnica del 16-12-26)",0),
  ("TABLEROS DE HIMA TERMINADOS — condición para la Pre-iFAT",D(2027,2,16),D(2027,2,16),1,"REQUISITO EXPLÍCITO del informe Nº1: «los tableros de HIMA son necesarios para la FAT y deben estar finalizados para el inicio de la Pre-iFAT». La adecuación de HARG termina el 11-04-27: 54 días tarde — PA-05",0),
  ("CIERRE DE CONSTRUCCIÓN DE TABLEROS",D(2027,2,16),D(2027,2,16),1,"Sin cambio declarado, pero el 07a consume los 40 días hábiles justos hasta esta fecha",0),
  ("PRE-iFAT INTERNA (pruebas integradas previas a la FAT con el cliente)",D(2027,2,16),D(2027,3,23),1,"Requiere además la disponibilidad confirmada de los equipos de Pluspetrol y de terceros para probar los vínculos de comunicación — PA-05",0),
  ("Emisión de documentos de configuración (Rev.A y Rev.0)",D(2027,2,19),D(2027,4,9),0,"12 documentos de configuración · manuales de operación y mantenimiento de SCADA, librería de bloques, lazos de control y licencias",0),
  ("REQ 4 — Aprobación de procedimientos FAT Rev.0",D(2027,2,24),D(2027,2,24),0,"El procedimiento FAT de SCADA (CA-PR-006) se emite en febrero de 2027; los de tableros ya están aprobados",0),
  ("Fin de configuración de PLC, comunicaciones y SCADA",D(2026,8,26),D(2027,3,23),1,"SCADA 64% y PLC 45% al 04-12-2026. 35 pantallas sobre el 80% y 27 sobre el 90%; LAS PANTALLAS DE SEGURIDAD ESTÁN PENDIENTES",0),
  ("FAT PCS + COMUNICACIONES (Inauco Neuquén)",D(2027,3,29),D(2027,4,22),1,"18 días · witness AESA/PPSA · LUGAR: Neuquén",0),
  ("FAT SIS — integración con HIMA (Inauco Neuquén)",D(2027,3,29),D(2027,4,26),1,"20 días · requiere presencia de HIMA y los tableros de marshalling adecuados",0),
  ("FIN DE FAT INTEGRAL",D(2027,4,26),D(2027,4,26),1,"HITO NUEVO — cierra con la FAT más tardía",0),
  ("Configuraciones post-FAT",D(2027,4,27),D(2027,5,17),0,"Se extiende 13 días más allá de la entrega de tableros",0),
  ("LIBERACIÓN Y ENTREGA DE TABLEROS (camión de AESA, Inauco Neuquén)",D(2027,5,4),D(2027,5,4),1,"HITO FINAL — RATIFICADO POR EL INFORME Nº1: los cinco equipos (7A, 7B, COM-07, COM-SE3 y COM-SE4) en plazo, cero días de desvío. Fuera del corte: ingeniería Rev.CAF el 21-05-27, tareas en campo desde el 18-05-27 y Data Book conforme a obra el 18-06-27",0),
 ]),
 ("HPH — HIMA Paul Hildebrandt (Alemania) · tableros de marshalling","HPH","6A1B9A",[
  ("Inicio de contrato / proyecto",D(2026,7,10),D(2026,7,10),0,"PO/NP 4509010341 · CPF-ESD-MC-07A, CPF-PSS-MC-07A y CPF-PSS-MC-07B",0),
  ("Inicio de ingeniería",D(2026,8,14),D(2026,8,14),0,"",0),
  ("Ingeniería de detalle / especificación",D(2026,8,17),D(2026,9,11),0,"Estado general de ingeniería: 80% al 15-10-26",0),
  ("ACOPIO / disposición de materiales",D(2026,9,14),D(2026,10,16),1,"MATERIAL DE LA ORDEN PRINCIPAL ENTREGADO. Orden ampliada: material reservado en ERP",1),
  ("Fin de ingeniería / CAD — FREEZING POINT",D(2026,9,18),D(2026,9,18),1,"Cierra ingeniería",0),
  ("FABRICACIÓN DE LOS TABLEROS DE MARSHALLING",D(2026,9,21),D(2026,10,15),1,"COMPLETADA para los 3 tableros — plan 06-11-26, unas 3 semanas de adelanto",0),
  ("Emisión de documentación de ingeniería (diagramas de conexionado)",D(2026,10,21),D(2026,10,21),0,"3 documentos DC-001/002/003 Rev.0, uno por tablero",0),
  ("LETTER OF CREDIT de la orden ampliada (AESA)",D(2026,10,30),D(2026,10,30),1,"INSUMO DE AESA — único pendiente que HPH imputa al EPC",0),
  ("Emisión de documentación de ingeniería (cálculos térmicos y procedimientos FAT/SAT)",D(2026,10,30),D(2026,10,30),0,"Cronograma de ing. y suministro, cálculos de consumo y disipación, proc. FAT y SAT",0),
  ("Inspección / HW check de los 3 tableros",D(2026,10,26),D(2026,11,8),1,"Semana 44 o 45 según el informe · más un «remote HW check» con fecha A DEFINIR",0),
  ("Preparación de despacho (packing)",D(2026,11,9),D(2026,11,20),0,"",0),
  ("Listo para despacho",D(2026,11,20),D(2026,11,20),1,"",0),
  ("Despacho / shipping",D(2026,11,23),D(2026,12,14),1,"Con la fabricación terminada, evaluar adelantar el despacho",0),
  ("Documentación de entrega enviada",D(2026,12,4),D(2026,12,4),0,"",0),
  ("Entrega DAP Ezeiza AEROPUERTO (Argentina)",D(2026,12,15),D(2026,12,15),1,"CONFIRMADA sin desvío: fecha contractual = fecha objetivo en los 3 tableros",0),
  ("Despacho de los 3 gabinetes hacia INAUCO (informado por AESA en la KOM del 16-12)",D(2026,12,14),D(2026,12,18),1,"PRIMERA CONFIRMACIÓN DE MOVIMIENTO desde el 15-10-26: AESA informó en la KOM técnica que los tres gabinetes de HIMA Alemania estaban previstos para despacho hacia INAUCO durante esa semana. Queda abierta la alternativa planteada el 10-12 de retirarlos de Ezeiza y enviarlos al laboratorio de HIMA Argentina — PA-01",0),
  ("Nacionalización / despacho de aduana + transporte a base Inauco",D(2026,12,15),D(2027,1,25),1,"Entrega en aeropuerto: a confirmar modo de transporte y plazo real de aduana. DESTINO NO CERRADO: base Inauco (KOM del 16-12) o laboratorio de HIMA Argentina (propuesta del 10-12)",0),
  ("APERTURA, INSPECCIÓN Y DESCONSOLIDACIÓN CONJUNTA (AESA / HIMA / PPSA / Inauco)",D(2027,1,18),D(2027,1,22),1,"FECHA TENTATIVA acordada en la KOM técnica del 16-12-2026: semana del 18 de enero de 2027. Verifica los trabajos de adecuación y define su secuencia. La nota de la minuta pide hacerla con anticipación suficiente para preparar ingeniería, materiales y cableados",0),
  ("RECEPCIÓN DE TABLEROS EN BASE INAUCO",D(2027,1,25),D(2027,1,25),1,"HITO FINAL — habilita la adecuación de HARG",0),
 ]),
 ("HARG — HIMA Argentina · ingeniería, programación y FAT","HARG","00838F",[
  # H = actividad propia de HARG -> corrida SHIFT_HARG días desde la aceptación de la OC (25-11-26)
  # I = insumo de HPH (ya contratada) -> NO se mueve
  ("COLOCACIÓN DE LA OC POR AESA",OC_HARG,OC_HARG,1,"CUMPLIDA — nota de pedido de la OC 4900123904 «Servicios asociados al sistema de seguridad», enviada por AESA Compras el 20-11-2026, tras dos postergaciones (premisa Rev12: 01-11; premisa Rev13: 16-11). CIERRA PA-04",0),
  ("ACEPTACIÓN DE LA OC POR EL PROVEEDOR",ACEPT_HARG,ACEPT_HARG,1,"CUMPLIDA — HIMA Argentina confirmó la recepción y aceptación el 25-11-2026 y anunció la emisión del Order Confirmation formal con el cronograma actualizado. Es la fecha de arranque efectivo y el ancla del corrimiento de 72 días corridos",0),
  ("ALCANCE CONTRATADO (OC 4900123904)",ACEPT_HARG,ACEPT_HARG,0,"Configuración de la aplicación SIS · documentación · ADECUACIÓN de los tableros marshalling FGS/ESD-MC-007A, PSS-MC-007A y PSS-MC-007B (incluye canalizaciones, cableado interno, peinado e identificación de borneras y conductores) · MODIFICACIÓN de los tableros existentes CPF-PSS-SC-06A y CPF-PSS-MC-06A · FAT de hardware, FAT de software e iFAT · asistencia en SAT y puesta en marcha · documentación final",0),
  ("SEGUNDA ORDEN DE COMPRA — EN NEGOCIACIÓN",D(2026,12,10),D(2026,12,26),1,"PENDIENTE. HIMA pidió el 10-12-2026 postergar las KOM hasta recibirla «para realizar el lanzamiento con la totalidad del alcance contractual confirmado». AESA decidió no retrasarlas y dejar los puntos afectados en condición de HOLD — PA-26",0),
  ("KOM ADMINISTRATIVA",D(2026,12,15),D(2026,12,15),0,"REALIZADA. Cronograma preliminar, lista de documentos, certificaciones, entregables y documentación contractual. Prevista originalmente para el 11-12 y corrida una semana a pedido de HIMA",0),
  ("KOM TÉCNICA / DE INGENIERÍA",D(2026,12,16),D(2026,12,16),1,"REALIZADA, con participación de Pluspetrol. Definió los documentos que HIMA necesita de AESA, el criterio de codificación CFP2 con trazabilidad a los códigos anteriores, la actualización del cronograma y el tratamiento de los gabinetes y del paro de febrero",0),
  ("REUNIÓN TÉCNICA 2 — revisión gabinete por gabinete",D(2026,12,21),D(2026,12,21),1,"REALIZADA. Se revisaron ocho gabinetes (MC-02/MC-02A, MC-04, MC-06, MC-01 ESD, PCS Shelter 2, ESD Shelter 2, ESD Shelter 6 y SC/Rack 7). Los ocho quedaron con pendientes de definición de distribución, asignaciones y esquema de conexionado — PA-27",0),
  ("ENVÍO DE LA DOCUMENTACIÓN DE INGENIERÍA DE AESA A HIMA (10 documentos)",D(2026,12,16),D(2026,12,26),1,"PARCIAL — SEIS DE LOS DIEZ DOCUMENTOS ESTÁN EN ELABORACIÓN: diagramas de conexionado de campo PSS y ESD (Rev.0), lista de I/O (Rev.1), lista de I/O de Generación (Rev.1) y las matrices causa-efecto de CPF, EPF y Generación (Rev.1) — PA-28",0),
  ("CRONOGRAMA DETALLADO DEL PROVEEDOR",D(2026,12,31),D(2027,1,8),1,"COMPROMISO DE HIMA en la KOM técnica: presentarlo hacia fines de diciembre de 2026 o, como máximo, durante la primera semana de enero de 2027. Debe contemplar ingeniería, documentación, apertura y adecuación de gabinetes, FAT y liberación, y priorizar la FAT de hardware. REEMPLAZARÁ el corrimiento calculado de 72 días que hoy gobierna esta provisión",0),
  ("Documentación HARG — Doc. 1 (HW y otros)",SH(D(2026,9,14)),SH(D(2026,9,25)),0,"2 semanas · corrido +72 d desde el plan original, contados desde la aceptación de la OC",0),
  ("Programación HARG — Recurso 1",SH(D(2026,9,21)),SH(D(2027,1,29)),1,"11 semanas · corrido +72 d · 02-12-26 → 11-04-27",0),
  ("Documentación HPH — Doc. 1 (INTERFASE)",D(2026,9,28),D(2026,10,16),0,"Insumo de HPH (3,5 semanas) — NO se corre",0),
  ("Ingeniería de Aplicación SIS y documentación (INTERFASE HPH)",D(2026,11,9),D(2026,12,18),1,"6 semanas — a definir por HPH; NO se corre",0),
  ("Documentación HARG — Doc. 2 (Modbus)",SH(D(2026,11,9)),SH(D(2026,11,13)),0,"1 semana · 20-24/01/27 con el corrimiento de 72 d. Es el insumo que Inauco reclama desde el 10-12-26 para cerrar el direccionamiento del SCADA — PA-16",0),
  ("Fabricación HPH — entrega DIC-2026 (INTERFASE)",D(2026,12,21),D(2026,12,21),1,"Insumo de HPH — NO se corre",0),
  ("INTERVENCIÓN DE GABINETES EXISTENTES — PARO DE PLANTA (5 tareas)",D(2027,2,1),D(2027,2,28),1,"FRENTE NUEVO. Conexionados en CPF-PSS-MC-04A (MIPA23010 y MIPD23010), CPF-ESD-MC-04A (instrumentos de F&G) y CPF-USS-MC-05A (MIUD-99010 y par simple C-PIT-91025), en los shelters INS004 e INS005. HIMA declaró que no estaban completamente identificadas en el alcance inicial y que completarlas antes de febrero podría resultar difícil — PA-27",0),
  ("INTERVENCIÓN DE GABINETES EXISTENTES — FUERA DEL PARO (12 tareas)",D(2027,3,1),D(2027,6,30),0,"Entradas y salidas en CPF-ESD-MC-001, CPF-ESD-MC-02A, CPF-ESD-MC-04A, CPF-USS-MC-05A, CPF-PSS-MC-06A y CPF-ESD-MC-06A, más las señales de Generación. En cada caso falta decidir si se monta bornera frontera de campo: si se monta, HIMA provee los bornes y hace el cross wiring interno — PA-27",0),
  ("Adecuación de tableros marshalling (INTERFASE Inauco)",SH(D(2026,12,21)),SH(D(2027,1,29)),1,"6 semanas · corrido +72 d. Arranca el 03-03-27 y termina el 11-04-27, es decir 54 DÍAS DESPUÉS del 16-02-27 en que Inauco necesita los tableros terminados para su Pre-iFAT. Aun arrancando el 18-01-27, apenas recibidos, cerraría el 01-03-27: el desfase mínimo es de dos semanas — PA-05",0),
  ("Programación HARG — Recurso 2",SH(D(2027,1,4)),SH(D(2027,1,29)),0,"5 semanas · corrido +72 d",0),
  ("Documentación HARG — Doc. 3 (Proc. FAT e IFAT)",SH(D(2027,1,25)),SH(D(2027,2,12)),0,"3 semanas · corrido +72 d",0),
  ("FAT",SH(D(2027,2,24)),SH(D(2027,2,26)),1,"0,5 semana · 07-09/05/27: cae ONCE DÍAS DESPUÉS del cierre de la FAT SIS conjunta de Inauco (26-04-27). AESA pidió en la KOM priorizar la FAT de hardware para no demorar las actividades de campo — PA-05",0),
  ("IFAT (Recursos 1 y 2)",SH(D(2027,3,1)),SH(D(2027,3,12)),1,"2 semanas · 12-23/05/27. HIMA la proyecta «entre fines de abril y mayo» y AESA pidió evaluar ajustes que no afecten los hitos principales — PA-05",0),
  ("Documentación HARG — Doc. 5 (Proy. Doc.) y HPH Doc. 2",SH(D(2027,3,18)),SH(D(2027,3,22)),0,"Documentación de cierre · corrido +72 d",0),
  ("ENTREGA DEL ALCANCE HARG (IFAT + documentación)",SH(D(2027,3,12)),SH(D(2027,3,22)),1,"HITO FINAL — 02-06-2027. Cierra 29 días DESPUÉS de la liberación de tableros de Inauco (04-05-27) y es la fecha más tardía del camino crítico de sistemas. Sujeto a la reemisión del cronograma del proveedor, comprometida para la primera semana de enero",0),
 ]),
]

# ---------------- Puntos de atención (Rev3) ----------------
# clave: (provisión, hito) -> código de PA
PA_MARK={
 ("HPH — HIMA Paul Hildebrandt (Alemania) · tableros de marshalling","Entrega DAP Ezeiza AEROPUERTO (Argentina)"):"PA-01",
 ("HPH — HIMA Paul Hildebrandt (Alemania) · tableros de marshalling","LETTER OF CREDIT de la orden ampliada (AESA)"):"PA-14",
 ("HPH — HIMA Paul Hildebrandt (Alemania) · tableros de marshalling","Listo para despacho"):"PA-15",
 ("HPH — HIMA Paul Hildebrandt (Alemania) · tableros de marshalling","Despacho / shipping"):"PA-15",
 ("HPH — HIMA Paul Hildebrandt (Alemania) · tableros de marshalling","Nacionalización / despacho de aduana + transporte a base Inauco"):"PA-01",
 ("HPH — HIMA Paul Hildebrandt (Alemania) · tableros de marshalling","RECEPCIÓN DE TABLEROS EN BASE INAUCO"):"PA-02",
 ("Inauco — PCS / SCADA / Comunicaciones","REQ 2 — Recepción tableros HIMA en base Inauco (insumo HPH)"):"PA-02",
 ("Inauco — PCS / SCADA / Comunicaciones","Recepción de OC de MANO DE OBRA DE CAMPO (AESA)"):"PA-16",
 ("Inauco — PCS / SCADA / Comunicaciones","FREEZING POINT DE CONFIGURACIÓN (16 semanas antes de la iFAT)"):"PA-16",
 ("Inauco — PCS / SCADA / Comunicaciones","TABLEROS DE HIMA TERMINADOS — condición para la Pre-iFAT"):"PA-05",
 ("Inauco — PCS / SCADA / Comunicaciones","Fabricación tablero CPF2-PCS-SC-07a (PCS + marshalling · 3 gabinetes)"):"PA-25",
 ("Inauco — PCS / SCADA / Comunicaciones","Fabricación rack de comunicaciones CPF-COM-07"):"PA-06",
 ("HPH — HIMA Paul Hildebrandt (Alemania) · tableros de marshalling","Despacho de los 3 gabinetes hacia INAUCO (informado por AESA en la KOM del 16-12)"):"PA-01",
 ("HPH — HIMA Paul Hildebrandt (Alemania) · tableros de marshalling","APERTURA, INSPECCIÓN Y DESCONSOLIDACIÓN CONJUNTA (AESA / HIMA / PPSA / Inauco)"):"PA-01",
 ("HARG — HIMA Argentina · ingeniería, programación y FAT","SEGUNDA ORDEN DE COMPRA — EN NEGOCIACIÓN"):"PA-26",
 ("HARG — HIMA Argentina · ingeniería, programación y FAT","REUNIÓN TÉCNICA 2 — revisión gabinete por gabinete"):"PA-27",
 ("HARG — HIMA Argentina · ingeniería, programación y FAT","INTERVENCIÓN DE GABINETES EXISTENTES — PARO DE PLANTA (5 tareas)"):"PA-27",
 ("HARG — HIMA Argentina · ingeniería, programación y FAT","INTERVENCIÓN DE GABINETES EXISTENTES — FUERA DEL PARO (12 tareas)"):"PA-27",
 ("HARG — HIMA Argentina · ingeniería, programación y FAT","ENVÍO DE LA DOCUMENTACIÓN DE INGENIERÍA DE AESA A HIMA (10 documentos)"):"PA-28",
 ("HARG — HIMA Argentina · ingeniería, programación y FAT","CRONOGRAMA DETALLADO DEL PROVEEDOR"):"PA-26",
 ("Inauco — PCS / SCADA / Comunicaciones","REQ 1 — Recepción de ingeniería de AESA (5 entregas escalonadas)"):"PA-16",
 ("Inauco — PCS / SCADA / Comunicaciones","Pruebas de integración con ABB (PMS) en Buenos Aires"):"PA-03",
 ("ABB — PMS (Power Management System)","Pruebas de Maqueta Integrada PMS/CCM/PCS — CPF2 (integración con PCS Inauco)"):"PA-03",
 ("ABB — PMS (Power Management System)","Configuración de variables de comunicación y lógicas del sistema"):"PA-11",
 ("ABB — PMS (Power Management System)","Configuración / programación del sistema"):"PA-11",
 ("ABB — PMS (Power Management System)","INICIO DE ARMADO DE TABLEROS"):"PA-18",
 ("ABB — PMS (Power Management System)","FIN DE ARMADO DE TABLEROS"):"PA-18",
 ("ABB — PMS (Power Management System)","FAT Tableros + Sistema"):"PA-18",
 ("ABB — PMS (Power Management System)","Emisión de procedimientos de FAT y SAT (Rev.A)"):"PA-21",
 ("ABB — PMS (Power Management System)","Aprobación de procedimientos FAT / SAT Rev.0 (AESA)"):"PA-21",
 ("ABB — PMS (Power Management System)","Pruebas de Maqueta Integrada PMS/CCM/PCS — CPF1"):"PA-20",
 ("ABB — PMS (Power Management System)","Emisión de procedimientos de FAT y SAT Rev.0"):"PA-21",
 ("ABB — PMS (Power Management System)","Aprobación de procedimientos FAT / SAT Rev.A (AESA)"):"PA-21",
 ("ABB — Sala Eléctrica SE#3 (BT)","FAT EN FÁBRICA DE ORIGEN — equipos"):"PA-22",
 ("ABB — Sala Eléctrica SE#3 (BT)","ACOPIO — Rectificadores / UPS / baterías"):"PA-22",
 ("ABB — Sala Eléctrica SE#4 (MT)","FAT EN FÁBRICA DE ORIGEN — equipos"):"PA-24",
 ("ABB — Ductos de barras","Aprobación de diseño"):"PA-07",
 ("CAT Miron — Transformadores (13 unidades)","FAT PARCIAL SOLICITADA POR EL PROVEEDOR"):"PA-23",
 ("CAT Miron — Transformadores (13 unidades)","ENSAYOS CON PUNTO DE RETENCIÓN — RESTO DEL ALCANCE"):"PA-23",
 ("CAT Miron — Transformadores (13 unidades)","CONFIRMACIÓN DE RECEPCIÓN DE LOS 4 LOTES"):"PA-23",
 ("HARG — HIMA Argentina · ingeniería, programación y FAT","ACEPTACIÓN DE LA OC POR EL PROVEEDOR"):"PA-05",
 ("HARG — HIMA Argentina · ingeniería, programación y FAT","FAT"):"PA-05",
 ("ABB — PMS (Power Management System)","ENTREGA DE EQUIPAMIENTO EN SHELTER"):"PA-12",
 ("ABB — Sala Eléctrica SE#3 (BT)","Ensayos PMS en sala (INTERFASE — contrato PMS)"):"PA-12",
 ("ABB — Sala Eléctrica SE#4 (MT)","Ensayos PMS en sala (INTERFASE — contrato PMS)"):"PA-12",
 ("ABB — Ductos de barras","Emisión layout instalación + detalle conexionado trafo"):"PA-07",
 ("CAT Miron — Transformadores (13 unidades)","Ensayos internos de laboratorio"):"PA-09",
 ("CAT Miron — Transformadores (13 unidades)","Fabricación de núcleos — TERCERIZADA (Villa Martelli)"):"PA-17",
 ("CAT Miron — Transformadores (13 unidades)","ENTREGA lote 1 — OT 5209 (4 un.) + OT 5210 (2 un.)"):"PA-10",
 ("CAT Miron — Transformadores (13 unidades)","ENTREGA lote 2 — OT 5212 (2 un.) EN BAÑO DE ACEITE"):"PA-10",
 ("CAT Miron — Transformadores (13 unidades)","ENTREGA FINAL — OT 5211 (2 un.) · cierre de la provisión"):"PA-10",
 ("ABB — Ductos de barras","ENTREGA DE EQUIPOS EN SITIO"):"PA-07",
 ("ABB — Ductos de barras","FREEZING POINT — inicio de diseño"):"PA-07",
 ("ABB — Ductos de barras","FREEZING POINT — cierre de diseño"):"PA-07",
 ("ABB — Sala Eléctrica SE#3 (BT)","FREEZING POINT — ingeniería básica"):"PA-08",
 ("ABB — Sala Eléctrica SE#3 (BT)","Aprobación de ingeniería básica"):"PA-08",
 ("ABB — Sala Eléctrica SE#3 (BT)","Aprobación de ingeniería de detalle — SALA"):"PA-08",
 ("ABB — Sala Eléctrica SE#3 (BT)","FREEZING POINT — ingeniería de detalle"):"PA-08",
 ("ABB — Sala Eléctrica SE#4 (MT)","FREEZING POINT — ingeniería básica"):"PA-08",
 ("ABB — Sala Eléctrica SE#4 (MT)","Aprobación de ingeniería básica"):"PA-08",
 ("ABB — Sala Eléctrica SE#4 (MT)","Aprobación de ingeniería de detalle — SALA"):"PA-08",
 ("ABB — Sala Eléctrica SE#4 (MT)","FREEZING POINT — ingeniería de detalle"):"PA-08",
 ("ABB — Sala Eléctrica SE#3 (BT)","Fabricación del shelter (base, estructura, revestimiento, pintura, inst. eléctrica)"):"PA-13",
 ("ABB — Sala Eléctrica SE#4 (MT)","Fabricación del shelter (base, estructura, revestimiento, pintura, inst. eléctrica)"):"PA-13",
 ("ABB — Ductos de barras","Diseño de ductos de barras"):"PA-07",
 ("HARG — HIMA Argentina · ingeniería, programación y FAT","COLOCACIÓN DE LA OC POR AESA"):"PA-04",
 ("HARG — HIMA Argentina · ingeniería, programación y FAT","Documentación HARG — Doc. 1 (HW y otros)"):"PA-04",
 ("HARG — HIMA Argentina · ingeniería, programación y FAT","Programación HARG — Recurso 1"):"PA-04",
 ("HARG — HIMA Argentina · ingeniería, programación y FAT","Documentación HARG — Doc. 2 (Modbus)"):"PA-04",
 ("HARG — HIMA Argentina · ingeniería, programación y FAT","Adecuación de tableros marshalling (INTERFASE Inauco)"):"PA-05",
 ("Inauco — PCS / SCADA / Comunicaciones","PRE-iFAT INTERNA (pruebas integradas previas a la FAT con el cliente)"):"PA-05",
 ("HARG — HIMA Argentina · ingeniería, programación y FAT","IFAT (Recursos 1 y 2)"):"PA-05",
 ("HARG — HIMA Argentina · ingeniería, programación y FAT","ENTREGA DEL ALCANCE HARG (IFAT + documentación)"):"PA-05",
 ("Inauco — PCS / SCADA / Comunicaciones","LIBERACIÓN Y ENTREGA DE TABLEROS (camión de AESA, Inauco Neuquén)"):"PA-05",
}
PUNTOS=[
 dict(cod="PA-25", tit="Tres adicionales de Inauco siguen sin orden de compra y uno de ellos frena el montaje del tablero 7A",
      inter="AESA Suministros → Inauco",
      plan="Inauco presentó tres cotizaciones de adicionales y ninguna tiene OC: P00208-SRL del 29-10-2026 (nuevos templates para bombas, con desarrollo, pre-FAT, validación con Pluspetrol e ingeniería del faceplate dinámico), P00209-SRL del 30-10-2026 (cinco barreras de seguridad intrínseca FEMA I3D en el tablero 7A para los caudalímetros Propak, más dos de repuesto, con ingeniería sobre cuatro documentos y montaje) y P00214-SRL del 13-11-2026 (siete barreras y consumibles). El informe Nº1 fija la fecha límite el 31-12-2026.",
      riesgo="El Adicional 2 no es documental: son componentes físicos que Inauco debe comprar y recibir ANTES del montaje de los componentes del tablero 7A. Y el 7A es justamente el tablero sin holgura: sus 40 días hábiles de construcción, contados desde mediados de diciembre, llegan exactos al cierre de construcción del 16-02-2027. Una OC emitida en enero obliga a abrir un tablero ya armado o a correr el cierre.",
      impacto="Afecta el eslabón más ajustado del cronograma de Inauco. Además, el Adicional 1 incluye una validación con Pluspetrol que, si se emite tarde, cae encima de la ventana de configuración que cierra el 23-03-2027.",
      real="Vence el 31-12-2026, en una semana. Tres cotizaciones desde hace entre seis y ocho semanas.",
      accion="Resolver las tres cotizaciones antes del 31-12-2026 o, como mínimo, emitir la del Adicional 2 (P00209-SRL y P00214-SRL) para que Inauco pueda comprar las barreras. Si alguna se rechaza, comunicarlo también por escrito: lo que no puede quedar es sin respuesta con el tablero en armado.",
      sev="ALTA"),
 dict(cod="PA-26", tit="Hay una segunda orden de compra de HIMA Argentina en negociación y parte del alcance quedó en HOLD",
      inter="AESA Suministros → HARG (HIMA Argentina)",
      plan="La OC 4900123904, aceptada el 25-11-2026, cubre la configuración de la aplicación SIS, la documentación, la adecuación de los marshalling FGS/ESD-MC-007A, PSS-MC-007A y PSS-MC-007B, la modificación de los tableros existentes CPF-PSS-SC-06A y CPF-PSS-MC-06A, las FAT de hardware y software, la iFAT, la asistencia en SAT y puesta en marcha y la documentación final. El 10-12-2026 HIMA pidió postergar las reuniones de lanzamiento «hasta que hayamos recibido la orden de compra pendiente, de manera de poder realizar el lanzamiento del proyecto con la totalidad del alcance contractual confirmado». AESA resolvió no retrasarlas y dejar asentados los puntos que quedan en condición de HOLD hasta que se formalicen las nuevas propuestas u órdenes en negociación.",
      riesgo="El proyecto arrancó con el alcance partido en dos: lo contratado y lo que está en negociación. El trabajo de los gabinetes existentes y el paro de febrero (PA-27) caen con alta probabilidad en la parte no contratada, y HIMA ya declaró que esas actividades no estaban completamente identificadas en el alcance inicial.",
      impacto="Mientras la segunda OC no se formalice, HIMA puede legítimamente no planificar ni comprar materiales para ese alcance. El cronograma detallado que el proveedor se comprometió a presentar la primera semana de enero se elaborará sobre el alcance vigente, no sobre el total: si la OC llega después, el cronograma se rehace.",
      real="Pendiente al 26-12-2026. El cronograma del proveedor vence la primera semana de enero de 2027.",
      accion="Cerrar la segunda OC antes de que HIMA emita el cronograma detallado, para que éste cubra el alcance completo y no haya que rehacerlo. Si no llegara a tiempo, pedir que el cronograma identifique explícitamente qué actividades quedan en HOLD y con qué plazo de reacción desde la OC.",
      sev="ALTA"),
 dict(cod="PA-27", tit="El trabajo sobre los gabinetes existentes y el paro de febrero es un frente nuevo que HIMA no tenía identificado",
      inter="AESA Ingeniería / Construcciones → HARG · Pluspetrol (operación)",
      plan="El relevamiento de AESA identifica diecisiete intervenciones sobre gabinetes existentes: cinco a ejecutar durante el paro de planta de febrero de 2027 —conexionados en CPF-PSS-MC-04A (multipares MIPA23010 y MIPD23010), CPF-ESD-MC-04A (instrumentos de F&G) y CPF-USS-MC-05A (MIUD-99010 y el par simple C-PIT-91025), en los shelters INS004 e INS005— y doce fuera del paro, en CPF-ESD-MC-001, CPF-ESD-MC-02A, CPF-ESD-MC-04A, CPF-USS-MC-05A, CPF-PSS-MC-06A, CPF-ESD-MC-06A y la zona de Generación. En la KOM técnica del 16-12, AESA planteó aprovechar el paro para instalar las borneras y conectar los multipares. HIMA respondió que las actividades no estaban completamente identificadas dentro del alcance inicialmente considerado, que necesita el detalle de las intervenciones solicitadas y que completar todas las modificaciones antes de febrero podría resultar difícil por los tiempos de ingeniería y de materiales.",
      riesgo="Hay una decisión de diseño sin tomar que se repite en las diecisiete tareas: si se monta o no bornera frontera de campo en cada gabinete. Si se monta, HIMA debe proveer los bornes y ejecutar el cross wiring interno —material y mano de obra que hoy nadie compró—; si no, el multipar de campo se conecta directamente en la bornera spare, con poco espacio para el cableado. La reunión técnica del 21-12 revisó ocho gabinetes y los ocho quedaron con pendientes de distribución, asignaciones o esquema de conexionado. Para los detectores de F&G se agrega la conversión de cuatro hilos a tres hilos con barreras y la verificación de disponibilidad de ETAs.",
      impacto="El paro de planta es una ventana que no se repite: lo que no entra en febrero espera al siguiente. Y los trabajos se hacen sobre instalaciones operativas del sistema de seguridad existente, de modo que un error no es un retrabajo, es una indisponibilidad de protección. Se suma el Rack 7, que la reunión del 21-12 destacó como necesario para actividades de comisionado previas al paro.",
      real="El paro es en febrero de 2027: quedan unas seis semanas y el alcance todavía no está cerrado ni contratado.",
      accion="Esta semana: (1) decidir gabinete por gabinete si se monta bornera frontera, y emitir esa definición como documento, no como correo; (2) cerrar con HIMA el alcance y los materiales del paro y formalizarlo en la OC pendiente (PA-26); (3) pedirle a HIMA, dentro del cronograma detallado de enero, la lista de materiales con su plazo de entrega, para saber antes de fin de enero qué entra en febrero y qué no; (4) definir la secuencia de montaje e integración del Rack 7 con el cronograma de comisionado.",
      sev="ALTA"),
 dict(cod="PA-28", tit="Seis de los diez documentos de ingeniería que HIMA necesita para arrancar están en elaboración",
      inter="AESA Ingeniería → HARG (HIMA Argentina)",
      plan="En la KOM técnica del 16-12-2026 HIMA pidió las últimas revisiones disponibles de las matrices de causa y efecto, los listados de entradas y salidas, los listados de cables, los diagramas de conexionado, las asignaciones de señales y las especificaciones técnicas del sistema de seguridad. AESA armó la lista de envío: planilla de reservas Rev.6 del 09-12-26, compilado de P&IDs CPF2 Rev.1, ACAL-00102-DC-K-0002 y -0003 (diagramas de conexionado de campo PSS y ESD, Rev.0 EN ELABORACIÓN), ACAL-00102-LI-K-0002 (listado de alarmas, Rev.0), ACAL-00102-LS-K-0001 (lista de I/O, Rev.1 EN ELABORACIÓN), ACAL-00670-DC-K-0002 (conexionado de Generación, Rev.A), ACAL-00670-LS-K-0001 (I/O de Generación, Rev.1 EN ELABORACIÓN) y las tres matrices causa-efecto ACAL-00100-GA-Y-0001, -0002 y ACAL-00670-GA-Y-0001 (Rev.1 EN ELABORACIÓN).",
      riesgo="Seis de los diez están en elaboración, y entre ellos están los dos documentos que gobiernan toda la programación del SIS: la lista de entradas y salidas y las matrices de causa y efecto. HIMA puede empezar a leer, no a configurar. Pluspetrol pidió además evitar documentos duplicados que generen inconsistencias entre revisiones vigentes, y queda por resolver el criterio de codificación CFP2 con trazabilidad a los códigos anteriores.",
      impacto="Es el mismo cuello de botella que PA-16 en Inauco y PA-11 en ABB: tres proveedores esperando el mismo paquete de definiciones de señales. HIMA se comprometió a presentar su cronograma detallado la primera semana de enero; si lo construye sobre documentos en elaboración, las fechas que entregue serán tan provisorias como las entradas.",
      real="Al 26-12-2026 seis documentos en elaboración, sin fecha de emisión comprometida.",
      accion="Fijar una fecha de emisión para cada uno de los seis documentos en elaboración y comunicarla a HIMA junto con el envío de los cuatro que ya están listos, para que el cronograma de enero se construya sobre fechas y no sobre incertidumbre. Acordar el criterio de codificación con Control Documental de AESA y de Pluspetrol antes de la primera emisión, para no reemitir después. Severidad MEDIA mientras no haya una fecha comprometida incumplida: sube a ALTA si los seis documentos no tienen fecha de emisión antes del 15-01-2027.",
      sev="MEDIA"),
 dict(cod="PA-29", tit="Las reservas del gabinete 600-SSS-MC-001 de Generación llevan once meses sin definición de Pluspetrol y nadie compró su adecuación",
      inter="Pluspetrol → AESA Ingeniería → HARG",
      plan="AESA pidió a Pluspetrol la definición de las reservas de I/O asociadas al sistema de seguridad de la zona de Generación el 30-01-2026, señalando la falta de reservas y la necesidad de adecuar el tablero. El correo no fue respondido. Se reiteró con la planilla consolidada Rev.3 el 15-04-2026, con la Rev.4 el 01-07-2026 y con la Rev.6 el 09-12-2026. AESA dejó constancia de que no está considerando la compra de hardware para este gabinete ni ningún servicio de adecuación, y que sólo se están adquiriendo los aisladores galvánicos para los detectores de gas y llama de la zona.",
      riesgo="La verificación técnica que aportó Pluspetrol el 14-12-2026 confirma el problema y lo agranda: en el tablero hay reservas de I/O y las FTA están conectadas con los módulos, pero faltan los bornes de marshalling para los multicables de campo, no existe cableado de cruzada entre las FTA y las borneras de campo —hay que armar los grupos y cablearlos—, y no hay alimentaciones suficientes para los cinco transmisores AT que deben instalarse; se evalúa retirar un grupo de breakers de los tableros de la ex Remota 8. Además hay que solicitar la adecuación del gabinete 600-SSS-MC-001, que hoy no está pedida a nadie.",
      impacto="Es alcance de obra sin proveedor asignado y sin presupuesto, sobre el sistema de seguridad de la zona de Generación. El propio Pluspetrol señala que conviene ejecutar ese cableado durante el paro de febrero, aprovechando la indisponibilidad del área: si no se define ahora, se pierde la ventana y queda para el paro siguiente.",
      real="Once meses sin respuesta, con cuatro pedidos. El paro de febrero es la ventana natural y está a seis semanas.",
      accion="Escalar la definición a Pluspetrol con fecha límite, planteando el problema en sus términos: sin la definición de reservas no hay hardware comprado ni servicio contratado para el 600-SSS-MC-001, y la ventana del paro de febrero se pierde. Resuelto eso, incorporar la adecuación del gabinete y el cableado de cruzada FTA-borneras al alcance de la segunda OC de HIMA (PA-26) o contratarlo por separado.",
      sev="ALTA"),
 dict(cod="PA-22", tit="La FAT del sistema UPS y baterías se realizó con observaciones que siguen sin cerrarse",
      inter="ABB Salas → KMT (Santa Fe) → AESA Calidad",
      plan="La FAT del sistema UPS y baterías se ejecutó del 18 al 20-11-2026 en Santa Fe, con invitación cursada a AESA. El informe Nº7 la registra con estado «Aprobada con comentarios» en el cuadro de previsión de FAT y, en el detalle de fabricación, consigna: «Sistema UPS y baterías: fabricado. FAT realizada con observaciones en proceso de resolución».",
      riesgo="Es la única de las cuatro FAT del período que no cerró limpia —el TGMT quedó aprobado y el CCM-005 también— y el informe no enumera cuáles son las observaciones, ni su criticidad, ni una fecha de cierre. La especialidad Tests/Inspección del paquete UPS sigue figurando en 0% en noviembre, con 100% previsto para diciembre.",
      impacto="El sistema UPS alimenta los servicios esenciales de ambas salas y su arribo al shelterista estaba previsto para fines de noviembre. Un equipo que viaja a Mendoza con observaciones abiertas las arrastra al montaje y a la FAT integral del shelter, donde corregirlas cuesta mucho más. Además bloquea la liberación formal y, con ella, la certificación del hito correspondiente.",
      real="Observaciones abiertas al 10-12-2026, sin listado ni fecha de cierre comprometida.",
      accion="Pedir a ABB el listado de observaciones de la FAT del UPS con su clasificación y plan de cierre, y definir si el equipo se libera para despacho al shelterista o se retiene hasta subsanarlas. No despachar a Mendoza con observaciones abiertas sin una decisión escrita.",
      sev="ALTA"),
 dict(cod="PA-23", tit="CAT Miron solicitó una FAT parcial el 02-12: la provisión se libera por lotes y el resto queda sin convocar",
      inter="CAT Miron → AESA Calidad / Construcciones",
      plan="El cronograma de CAT compromete cuatro ventanas de entrega: OT 5209 y 5210 (6 unidades) el 13-11-26 · OT 5212 (2 unidades en baño de aceite) el 27-11-26 · OT 5213 (3 unidades) el 04-12-26 · OT 5211 (2 unidades) el 11-12-26. El PIE Rev.A exige 14 puntos de retención con 10 días de aviso. El 02-12-2026 el proveedor solicitó una FAT PARCIAL.",
      riesgo="Una FAT parcial confirma que la provisión no se completa como un bloque: hay unidades listas y unidades que no. El pedido no viene acompañado del alcance —qué órdenes de trabajo y qué números de máquina incluye— ni de una fecha para las restantes. Al 11-12-2026, que es la fecha comprometida para la última entrega, no hay acta de recepción incorporada al expediente para ninguno de los cuatro lotes.",
      impacto="Afecta dos cosas distintas. En calidad: las unidades no incluidas en la FAT parcial quedan sin punto de retención convocado y pueden terminar liberadas contra protocolo documental. En obra: la recepción escalonada obliga a abrir el plan de almacenamiento por lotes, con dos unidades en baño de aceite que requieren conservación distinta de las once secas (PA-10) y siete meses de espera hasta los ductos de barras.",
      real="FAT parcial solicitada el 02-12-2026. Alcance y fecha del resto: sin definir.",
      accion="Pedir a CAT, por escrito y esta semana: el alcance exacto de la FAT parcial por número de máquina, el estado real de las cuatro entregas comprometidas y el cronograma de ensayos de las unidades restantes con los 10 días de aviso del PIE. Verificar con Construcciones qué transformadores están efectivamente en sitio y bajo qué condiciones de guarda.",
      sev="ALTA"),
 dict(cod="PA-24", tit="La certificación de diciembre de ABB Salas, por USD 1,76 millones, tiene dos hitos condicionados a acciones de AESA",
      inter="ABB Salas → AESA Suministros / Calidad / Finanzas",
      plan="El informe Nº7 detalla la certificación programada para diciembre: OC 45089944971 por USD 1.380.029,55 y OC 45089944973 por USD 377.156,58, en total USD 1.757.186,13. Dos hitos no están cerrados. El primero, USD 60.627,03 por el 25% de acopio de materiales en depósito ABB (posición 70), figura «supeditado a inspección de cajones en depósito ABB». El segundo, USD 377.696,44 por la aprobación de las FAT de los tableros CCM 6 y 7, «dependerá exclusivamente del desarrollo de la FAT y de la liberación de los tableros por parte de AESA/Pluspetrol y de los tiempos de gestión de la póliza de caución».",
      riesgo="Son dos trámites de AESA, no del proveedor: una inspección de acopio que hay que programar y una póliza de caución cuya gestión ABB señala expresamente como factor de tiempo. La facturación acumulada ya suma USD 2.778.216,02 en la OC 45089944971 y USD 1.004.931,09 en la 45089944973, con las certificaciones 5 a 8 todavía «a confirmar» en cobranza.",
      impacto="Un hito que no se certifica a tiempo no frena la fabricación, pero deteriora la relación comercial justo cuando se le está pidiendo al proveedor que sostenga fechas objetivo mejores que las contractuales en ambas salas. La póliza de caución, además, tiene un plazo de gestión propio que conviene arrancar antes de que la FAT de CCM 6 y 7 se apruebe, no después.",
      real="Diciembre de 2026: ambas acciones deberían resolverse dentro del mes.",
      accion="Programar con Calidad la inspección de cajones en depósito ABB antes de fin de diciembre, e iniciar en paralelo la gestión de la póliza de caución sin esperar al resultado de la FAT de CCM 6 y 7, que está programada para la primera quincena del mes.",
      sev="MEDIA"),
 dict(cod="PA-18", tit="El armado de los tableros del PMS sigue sin avance físico declarado y la prueba de la maqueta del 16-12 no se hizo",
      inter="ABB PMS → MEHCCO S.A. (taller) → FAT → entrega en shelter",
      plan="El informe de avance Nº6 (30-11-2026) registra, en Fabricación, «Inicio de Fabricación en las instalaciones del fabricante (Platina a utilizarse en la maqueta el 16 de diciembre)» y, entre los eventos del próximo mes, «continuar con el armado y fabricación de los tableros PMS SE#3 y SE#4». La especialidad Fabricación pasó de 0% a 25% y el pronóstico de ABB para diciembre es 75%. El cronograma vigente sigue ubicando el FIN DE ARMADO el 17-12-2026.",
      riesgo="Hay ahora una verificación externa. El informe Nº1 de Inauco, emitido el 21-12-2026 y cerrado al 18-12, consigna que las pruebas con ABB en Buenos Aires fueron reprogramadas a enero o febrero de 2027: la prueba del 16-12 —para la cual ABB declaraba estar fabricando la platina— NO SE EJECUTÓ. Con eso, la única actividad física que el informe Nº6 declaraba en Fabricación tampoco tuvo lugar en la fecha prevista.",
      impacto="Arrastra las pruebas internas pre-FAT, la FAT del 25 al 29-01-2027 y la entrega de equipamiento en shelter del 17-02-2027, que es predecesora del montaje del PMS en ambas salas. El plan de certificación acordado ya ubica «contra finalización de la FAT» en feb-27 y «contra entrega de equipos» en mar-27: el esquema comercial de ABB está un mes por detrás del cronograma técnico y ese mes es, probablemente, el corrimiento real.",
      real="Fin de armado comprometido el 17-12-2026, sin confirmación. Con 75% pronosticado al 31-12, se ubica razonablemente en la segunda quincena de enero de 2027 y la FAT en febrero.",
      accion="Pedir a ABB el informe Nº7 con el cronograma del PMS recalculado, el detalle de qué tableros están efectivamente en montaje en MEHCCO y una fecha firme para la prueba de integración con Inauco, que depende de la tabla Modbus que AESA todavía no entregó (PA-03 y PA-11). Fijar en la misma nota si la FAT de enero se mantiene.",
      sev="ALTA"),
 dict(cod="PA-19", tit="CERRADO — La colisión de witness del 30 de noviembre se disolvió: la prueba de integración pasó al 16-12",
      inter="AESA Calidad / PPSA → ABB Salas (Sorocaba) + ABB PMS / Inauco (Buenos Aires)",
      plan="La Rev13 señalaba tres eventos con witness simultáneos el 30-11 y el 01-12-2026: FAT de TGMT y de CCM en Sorocaba (Brasil) y la prueba de integración PCS↔PMS en Buenos Aires.",
      riesgo="Con una sola dotación de Calidad, alguno de los tres eventos se caía o se aceptaba sin presenciar.",
      impacto="Ninguno: el informe PMS Nº6 reprogramó la prueba de integración al 16 de diciembre de 2026 y las dos FAT de Sorocaba se realizaron en su ventana. El TGMT quedó APROBADO para los dos tableros y el CCM-005 también.",
      real="RESUELTO. Queda en diciembre una convergencia menor y manejable: FAT de tableros auxiliares 15-16/12 en AMBA y prueba de integración 16-17/12 en Buenos Aires, ambas en el área metropolitana.",
      accion="Verificar que las dos agendas del 16-12 (FAT de auxiliares en AMBA y maqueta de integración) tengan inspector asignado por separado. Punto cerrado a los efectos del seguimiento.",
      sev="BAJA"),
 dict(cod="PA-20", tit="El módulo adicional de entradas del PMS está fuera del alcance de la orden de compra y la prueba del 16-12 lo necesita",
      inter="AESA Suministros → ABB (oferta OPP-26-8808080 Rev.0, típico DOL_TIPICO-01A)",
      plan="El informe Nº6 repite sin cambios lo que ya decía el Nº5: el 23-07-2026 AESA aceptó y solicitó avanzar con la gestión interna de ABB por el módulo adicional de entradas, para no impactar y poder realizar las pruebas de integración entre sistemas en los plazos solicitados (noviembre / diciembre). ABB vuelve a aclarar que «la gestión de esa PO y la ejecución de la misma no forma parte del presente alcance».",
      riesgo="La prueba de integración se hace el 16 y 17 de diciembre con la maqueta de CPF1 más los cubicles de UMC propios de CPF2. Si el módulo adicional no está comprado y disponible, la prueba se hace sobre una configuración incompleta y no cubre las señales que el módulo aporta.",
      impacto="Una integración validada parcialmente obliga a repetir el ensayo o a descubrir diferencias recién en la FAT, con el armado ya cerrado. La prueba es además la primera verificación real de la comunicación PCS↔PMS con Inauco.",
      real="Quedan días: la prueba es el 16-12-2026 y al 11-12 no consta en el expediente la emisión de la orden de compra por la oferta OPP-26-8808080 Rev.0.",
      accion="Verificar esta semana en Suministros el estado de esa orden de compra. Si no está colocada, dejar registrado por nota, antes del 16-12, qué alcance de señales NO se verifica en la prueba, para que no se dé por validado lo que no se ensayó.",
      sev="MEDIA"),
 dict(cod="PA-21", tit="Los procedimientos de FAT y SAT del PMS se postergan por segundo mes consecutivo y quedarían aprobados después de la FAT",
      inter="ABB PMS → AESA Ingeniería / Calidad",
      plan="La Rev12 preveía la emisión de los procedimientos de FAT y SAT Rev.A entre el 19 y el 30-10-2026. El informe Nº5 (30-10) los llevó a «eventos del próximo mes». El informe Nº6 (30-11) los vuelve a ubicar exactamente igual, en los eventos del próximo mes, dentro del desarrollo de ingeniería básica: protocolo de aceptación en fábrica y su registro, y protocolo de aceptación en sitio y su registro.",
      riesgo="Es la SEGUNDA postergación consecutiva, con dos meses acumulados. Arrastrando la cadena de emisión y revisión, la Rev.0 no quedaría aprobada antes de febrero de 2027, mientras la FAT sigue prevista del 25 al 29-01-2027: el protocolo con el que se debe ensayar llegaría DESPUÉS del ensayo.",
      impacto="Una FAT sin protocolo aprobado no se puede presenciar ni certificar: el hito de certificación «contra finalización de la FAT» (USD 176.044,57) queda bloqueado. ABB informa además que el protocolo de la FAT integral de las salas en planta shelterista se emitirá «en los próximos meses», sin fecha, y esa FAT es de cinco días con witness.",
      real="Al 11-12-2026 no se recibieron los procedimientos Rev.A, pedidos originalmente para octubre.",
      accion="Reclamar por nota formal a ABB la emisión de la Rev.A antes del 31-12-2026, con plazo de revisión de AESA de diez días hábiles, y condicionar la convocatoria a la FAT a tener el protocolo Rev.0 aprobado. Reclamar en la misma nota la fecha de emisión del protocolo de la FAT integral del shelter, pendiente desde octubre.",
      sev="ALTA"),
 dict(cod="PA-17", tit="La ventana para inspeccionar al subproveedor de núcleos de los transformadores se cerró sin que se hiciera la visita",
      inter="CAT Miron → subproveedor (Villa Martelli) → AESA Calidad",
      plan="El acta de inspección del 21-10-2026 informa que todo el proceso de fabricación de núcleos a partir de láminas de FeSi está tercerizado en una empresa afín a CAT ubicada en Villa Martelli, y deja constancia de que ese taller «será objeto de inspección en futuras visitas». La fabricación de núcleos corría del 07-09 al 06-11-2026.",
      riesgo="La ventana se cerró el 06-11-2026 y no consta que la visita se haya realizado. El núcleo gobierna las pérdidas en vacío y la corriente de excitación, dos de los ensayos con punto de retención del PIE: ya no hay forma de verificar el proceso, sólo el resultado.",
      impacto="Toda la verificación del núcleo queda ahora concentrada en los ensayos eléctricos de aceptación. Si uno de ellos sale fuera de tolerancia, no hay trazabilidad de proceso sobre la que apoyarse y la corrección implica rehacer el núcleo con la máquina ya cabinada.",
      real="Ventana vencida el 06-11-2026. Punto no subsanable por inspección de proceso.",
      accion="Dar por perdida la inspección de proceso y compensarla en el resultado: exigir que los ensayos de pérdidas en vacío, corriente de excitación y pérdidas en cortocircuito de TODAS las unidades se hagan con punto de retención presenciado, sin excepción, y pedir a CAT los certificados de trazabilidad del FeSi Legnano Teknoelectric contra cada número de máquina.",
      sev="MEDIA"),
 dict(cod="PA-16", tit="El freezing point de configuración de Inauco venció el 07-12 y la información que lo cierra sigue en AESA",
      inter="AESA Ingeniería / Suministros → Inauco",
      plan="La oferta de Inauco ubica el freezing point de la configuración 16 semanas antes de la iFAT, es decir alrededor del 07-12-2026. El 10-12-2026 Inauco solicitó formalmente a AESA la tabla Modbus del PMS, la información disponible de los vendors y la filosofía de operación de CPF2. El informe Nº1 enumera cuatro insumos pendientes: filosofía de operación, databook de vendors, documentación de HIMA (tabla Modbus y configuración) y listado de alarmas de SCADA. Suma además dos definiciones con fecha límite 31-12-2026: las nuevas señales para el listado de I/O (IN-LS-001, que debe reemitirse) y la tabla Modbus del PMS para las pruebas con ABB.",
      riesgo="El freezing point no es una formalidad: marca el punto a partir del cual cada cambio se paga en reconfiguración y reensayo. Está vencido y los cuatro insumos siguen abiertos. En paralelo, la parte del PCS que corresponde a los equipos de Flowserve no puede avanzar sin la filosofía de operación, y las pantallas de seguridad del SCADA están directamente pendientes porque dependen de la documentación de HIMA.",
      impacto="La configuración debe cerrar el 23-03-2027 y hoy va al 64% en SCADA y al 45% en PLC. Lo que falta no es volumen de trabajo sino información de entrada: sin ella, lo que se configure es provisorio. El listado de I/O ya está calificado AOM y debe reemitirse por nuevas señales que AESA todavía no definió. Queda además pendiente la OC de mano de obra de campo, que Inauco necesita antes del 18-05-2027.",
      real="Freezing point vencido el 07-12-2026. Las dos definiciones con plazo propio vencen el 31-12-2026.",
      accion="Armar una entrega única a Inauco antes del 31-12-2026 con los cuatro insumos: filosofía de operación de CPF2, databook de vendors, documentación de HIMA (tabla Modbus y print de configuración) y listado de alarmas de SCADA, más la definición de las nuevas señales del IN-LS-001. Es el mismo paquete de información que HIMA reclama en su KOM y que ABB reclama por tercer mes (PA-11 y PA-28): conviene resolverlo una sola vez para los tres proveedores. Emitir en paralelo la OC de mano de obra de campo.",
      sev="ALTA"),
 dict(cod="PA-14", tit="Letter of Credit de la orden de compra ampliada de HPH — a cargo de AESA, VENCIÓ el 30-10-2026",
      inter="AESA → HPH (HIMA Alemania)",
      plan="El Supplier Progress Report Nº 01 de HPH (15-10-2026) lista un ÚNICO pendiente prioritario y lo imputa a AESA: «Letter of Credit for the amended PO», con plazo solicitado el 30-10-2026. HPH ya procesó la orden ampliada y reservó el material adicional en su ERP.",
      riesgo="EL PLAZO VENCIÓ. Al 07-11-2026 no consta la emisión de la carta de crédito y HPH no emitió informe de avance posterior al Nº1. Sin ella HPH no libera el material adicional de la orden ampliada, con la fabricación de los tres tableros principales ya terminada y la inspección de la semana 44 o 45 sin resultado reportado.",
      impacto="Compromete la liberación y el despacho del alcance ampliado, y por lo tanto la entrega DAP del 15-12-26 que hoy está confirmada sin desvío. Es un trámite administrativo del EPC, no un problema técnico ni del proveedor.",
      real="30-10-2026, plazo pedido por HPH: VENCIDO hace ocho días sin confirmación de emisión.",
      accion="Confirmar con Finanzas y Suministros si la carta de crédito se emitió. Si no, gestionarla esta semana y pedir a HPH el informe de avance de octubre, que no se recibió, con el resultado de la inspección de la semana 44/45 y el estado del material de la orden ampliada.",
      sev="ALTA"),
 dict(cod="PA-15", tit="HPH no emite informe desde el 15-10: la única noticia de los tableros llegó por boca de AESA en la KOM de HIMA",
      inter="HPH (HIMA Paul Hildebrandt, Alemania) → AESA Suministros / Calidad",
      plan="El Supplier Progress Report Nº01 del 15-10-2026 declaraba la fabricación de los tres tableros completada, la ingeniería al 80% y la entrega DAP Ezeiza comprometida para el 15-12-2026. Desde entonces no hubo informe Nº2: son dos meses y medio.",
      riesgo="Lo que sabemos de los tableros no viene del proveedor sino de terceros. En la KOM técnica de HIMA Argentina del 16-12-2026, AESA informó que los tres gabinetes estaban previstos para despacho hacia INAUCO durante esa semana, y el 10-12 se había planteado retirarlos de Ezeiza para llevarlos al laboratorio de HIMA Argentina. Sigue sin constar: el resultado de la inspección de la semana 44/45, el remote HW check, la documentación de entrega, la confirmación del embarque y el estado de la carta de crédito vencida el 30-10 (PA-14).",
      impacto="Estos tableros son el primer eslabón del camino crítico de sistemas y la apertura conjunta de la semana del 18-01-2027 es la primera verificación física prevista. Llegar a esa apertura sin acta de inspección en origen significa descubrir en Neuquén lo que debió verificarse en Brühl.",
      real="Dos meses y medio sin informe. Entrega comprometida el 15-12-2026, ya vencida.",
      accion="Exigir a HPH el informe Nº2 con el acta de la inspección de fábrica, la documentación de embarque y el tracking, antes de la apertura conjunta de enero. Confirmar con el despachante el estado real de la nacionalización y cerrar el destino de los gabinetes (base Inauco o laboratorio de HIMA Argentina).",
      sev="ALTA"),
 dict(cod="PA-13", tit="Suministro de los equipos físicos de control de acceso de ambas salas, a cargo de AESA",
      inter="AESA → ABB Salas",
      plan="El informe Nº 6 lo reitera entre los tres temas pendientes prioritarios: «Control de acceso. Suministro de equipos físicos de acuerdo con cronograma de cada sala — Resp. AESA». El cronograma fija el suministro el 04-01-2027 para SE#4 y el 13-02-2027 para SE#3. Es la segunda vez consecutiva que ABB lo reclama.",
      riesgo="Es un suministro de AESA que se integra dentro de la fabricación del shelter, antes de la instalación eléctrica. Si llega tarde obliga a reabrir trabajos ya cerrados en el shelterista o a entregar la sala incompleta.",
      impacto="SE#4 instala en enero y SE#3 en febrero de 2027; ambas fechas caen sobre la instalación eléctrica del shelter. Un atraso aquí golpea directamente la FAT de sala y, por lo tanto, el despacho EXW.",
      real="04-01-2027 (SE#4) y 13-02-2027 (SE#3): la compra debe estar colocada con antelación suficiente.",
      accion="Confirmar con Suministros el estado de la compra de los equipos de control de acceso y su plazo de entrega, y comprometer con ABB la fecha de puesta a disposición en el shelterista. Quedan ocho semanas para la fecha de SE#4.",
      sev="ALTA"),
 dict(cod="PA-11", tit="Tercer mes consecutivo sin los mapas de señales que ABB reclama a AESA para configurar el PMS",
      inter="AESA Ingeniería → ABB PMS",
      plan="Los informes Nº4 (30-09), Nº5 (30-10) y Nº6 (30-11) listan los mismos tres pendientes prioritarios, palabra por palabra: (1) definiciones de señales cableadas en cada equipo con indicación de las borneras de vinculación al PMS —transformadores, generadores, seccionador bajo carga—; (2) mapa Modbus y definición de señales de los equipos a integrar —UPS, generadores, multimedidores—; (3) mapas Profinet y definición de señales de UMC y VFD.",
      riesgo="La especialidad Configuración arrancó igual: pasó de 0% a 25% en noviembre, adelantada respecto de lo previsto. Pero lo que se configuró es la base del sistema; las variables de comunicación dependen de estos mapas. Lo que hoy avanza sin ellos tendrá que rehacerse si los mapas traen sorpresas.",
      impacto="El mismo paquete de información es insumo de Inauco para el PCS (ver PA-16) y se verifica en la prueba de integración del 16-12. Si los mapas no están, la prueba valida la comunicación pero no el mapeo de señales, que es justamente donde aparecen los errores.",
      real="Tres meses de atraso. La prueba de integración es el 16 y 17 de diciembre de 2026.",
      accion="Emitir los tres documentos esta semana, aunque sea en revisión preliminar marcada como tal: para la prueba del 16-12 un mapa preliminar sirve y un mapa ausente no. Asignar un responsable único por el paquete, porque es el mismo insumo que reclaman ABB para el PMS e Inauco para el PCS y hoy lo piden por canales separados.",
      sev="ALTA"),
 dict(cod="PA-12", tit="Una sola FAT integral de 5 días frente a las dos ventanas de ensayos PMS del cronograma de salas",
      inter="ABB PMS ↔ ABB Salas ↔ AESA",
      plan="El informe Nº5 del PMS ratifica que ABB y AESA acordaron una FAT INTEGRAL de las salas EN PLANTA SHELTERISTA, de 5 días, verificando una muestra representativa de señales, y aclara que el protocolo de ensayos «será definido por ABB y emitido en los próximos meses», sin fecha. El cronograma del PMS la ubica del 25 al 31-03-2027. El informe Nº 6 de las salas, en cambio, mantiene DOS FAT de sala separadas en Mendoza: SE#4 del 22 al 26-02-2027 y SE#3 del 29-03 al 02-04-2027, más dos ventanas de «Ensayos PMS en sala» (SE#4 03-09/03 y SE#3 30/03-06/04/27).",
      riesgo="La FAT integral del PMS (25-31/03/27) coincide con la FAT de SE#3 en Mendoza (29/03-02/04/27), de modo que para la sala BT ambas lecturas convergen. Pero NO para SE#4: su FAT es del 22 al 26-02-27 y su despacho EXW el 25-03-27, un mes ANTES de la FAT integral del PMS.",
      impacto="Si prevalece una única FAT integral del 25 al 31-03-27, la sala MT ya estaría despachada y no podría participar. Si prevalecen dos campañas, ABB PMS debe rever el alcance y la duración de 5 días acordados, y prever una asistencia en febrero que hoy no tiene cargada.",
      real="Sin conciliar al 07-11-2026. El protocolo de ensayos no tiene fecha de emisión comprometida.",
      accion="Llevar el punto a la reunión semanal de seguimiento ABB/AESA y fijar el criterio antes de la emisión del protocolo: una campaña integral o dos por sala, y su encaje con los despachos EXW de cada shelter.",
      sev="ALTA"),
 dict(cod="PA-09", tit="Los puntos de retención del PIE de los transformadores se convocan parcialmente y el resto sigue sin fecha",
      inter="CAT Miron → AESA Calidad (14 puntos de retención con 10 días de aviso)",
      plan="El PIE 5155-00-0022-VE-CA-PE-001 Rev.A establece 14 puntos de retención obligatorios para el cliente, con 10 días de aviso previo: control dimensional, verificación de accesorios y dimensión final; nueve ensayos eléctricos (control de instrumentos, resistencia óhmica, resistencia de aislación, tensión aplicada, tensión inducida, relación de transformación y grupo de conexión, pérdidas en vacío y corriente de excitación, pérdidas y tensión de cortocircuito, y ensayo del conmutador); marcación de puntos de izaje, control de marcación y preparación para el despacho; y los protocolos de la documentación final. El cronograma del proveedor nunca incorporó estos ensayos como tarea con fecha.",
      riesgo="El 02-12-2026 CAT solicitó una FAT PARCIAL: hay fecha para una parte del alcance y ninguna para el resto. Con 13 transformadores en cinco órdenes de trabajo y entregas comprometidas el 13-11, 27-11, 04-12 y 11-12, una convocatoria parcial deja sin cubrir los puntos de retención de las unidades restantes.",
      impacto="Un ensayo con punto de retención que se ejecuta sin el cliente obliga a repetirlo o a liberar contra protocolo documental, trasladando el riesgo al sitio, con transformadores que van a estar siete meses almacenados antes de energizarse (PA-10).",
      real="FAT parcial solicitada el 02-12-2026. El resto del alcance, sin convocar al 11-12-2026.",
      accion="Pedir a CAT el cronograma de ensayos completo, por orden de trabajo y por número de máquina, con los 10 días de aviso que fija el PIE, y cruzarlo contra las cuatro ventanas de entrega. Ver PA-23 sobre el alcance de la FAT parcial.",
      sev="ALTA"),
 dict(cod="PA-10", tit="Los transformadores llegan siete meses antes que los ductos de barras que los vinculan",
      inter="CAT Miron ↔ ABB Ductos de barras ↔ AESA Construcciones",
      plan="CAT Miron entrega los 13 transformadores entre el 13-11 y el 11-12-2026. Los ductos de barras que los vinculan a las salas eléctricas entregan en sitio el 08-07-2027 (ver PA-07). DATO NUEVO del acta del 21-10-26: 11 unidades son SECAS CABINADAS y 2 —los elevadores de 2.000 kVA 0,4/13,86 kV de la OT 5212, máquinas 3497 y 3498— son EN BAÑO DE ACEITE.",
      riesgo="Desfase de aproximadamente 7 meses entre ambas entregas. Los transformadores quedan almacenados en obra sin poder vincularse, durante el verano y buena parte del otoño. Los dos elevadores en baño de aceite tienen requisitos de conservación DISTINTOS de los secos: control de nivel y de estanqueidad, y ensayo de rigidez dieléctrica del aceite antes de energizar.",
      impacto="Requiere prever superficie de almacenamiento, fundaciones o playa de acopio, y DOS planes de conservación distintos: para las 11 unidades secas, control de humedad ambiente y limpieza; para las 2 en baño de aceite, control de nivel, estanqueidad y verificación del aceite. Sin esos planes hay riesgo de observaciones en la recepción y de ensayos de re-verificación antes de energizar.",
      real="Almacenamiento efectivo: de nov-dic 2026 a jul 2027 como mínimo.",
      accion="Definir con Construcciones el sitio y las condiciones de acopio; solicitar a CAT Miron el procedimiento de almacenamiento prolongado y su garantía en esa condición; incorporar las verificaciones periódicas al plan de calidad. Evaluar si conviene escalonar la recepción en lugar de recibir las 13 unidades entre noviembre y diciembre.",
      sev="MEDIA"),
 dict(cod="PA-07", tit="Ductos de barras: la ingeniería básica está emitida y espera aprobación de AESA, con el plazo de entrega todavía sin confirmar",
      inter="AESA Ingeniería / Suministros → ABB Ductos → EAE (Turquía)",
      plan="El diseño arrancó el 21-09-2026, tras recibir la información de gabinetes de transformadores de MT y sus posiciones relativas. El informe Nº7 registra avance real: diseño 3D avanzado, con definición de tramos, soportes y piezas de acople, e INGENIERÍA BÁSICA EMITIDA PARA APROBACIÓN. La especialidad Ingeniería pasó al 80% en noviembre con 100% previsto para diciembre. ABB espera de AESA, dentro de diciembre, la confirmación del diseño de la conexión con los transformadores provistos por Miron y de la soportería en el exterior de la sala.",
      riesgo="Dos cosas siguen abiertas. La primera es la aprobación: ABB la pide para diciembre y es ahora el único insumo que separa al ducto de pasar a fabricación. La segunda es el plazo: el subproveedor EAE (Turquía) sigue figurando con fecha de entrega en origen «tbd», sin compromiso, y ABB continúa «trabajando en la confirmación del plazo de entrega y el posible impacto económico». Es el tercer mes con el mismo texto.",
      impacto="La entrega en sitio del 08-07-2027 es la más tardía de todo el paquete y es la que condiciona la energización: los transformadores llegan en noviembre y diciembre de 2026 y esperan siete meses al ducto que los vincula (PA-10). Además, AESA sigue sin responder el pedido de adecuar la fecha contractual de las posiciones 120, 130 y 140 de la OC 45089944971, que ABB reitera para evitar penalidades.",
      real="Aprobación de la ingeniería básica: diciembre de 2026, según pide ABB. Confirmación del plazo de EAE: sin fecha.",
      accion="(1) Aprobar la ingeniería básica de los ductos y definir la conexión con los transformadores de Miron y la soportería exterior antes de fin de diciembre. (2) Exigir a ABB, en la misma nota, la fecha de entrega comprometida por EAE y el impacto económico cuantificado, que lleva tres meses anunciado. (3) Responder formalmente el pedido de adecuación contractual de las posiciones 120/130/140: dos meses de silencio no mejoran la posición de AESA.",
      sev="ALTA"),
 dict(cod="PA-08", tit="La sala 3 entró en fabricación SIN la ingeniería constructiva aprobada, vencida desde septiembre",
      inter="AESA Ingeniería → ABB Salas → shelterista Bottino",
      plan="Los freezing points de ingeniería de las salas vencieron el 25-09-2026 (básica) y el 13-10-2026 (detalle). El informe Nº7 (10-12-2026) vuelve a declarar, por tercer mes consecutivo, que la ingeniería básica y la de detalle de las SALAS están con APROBACIÓN PARCIAL y que «se observan nuevos comentarios en las sucesivas revisiones que impiden la aprobación final y emisión de ingeniería para fabricación». ABB la incluye entre los temas pendientes prioritarios como «acción requerida por parte de AESA para el mes de diciembre».",
      riesgo="Lo que cambia respecto de la Rev13 es que la fabricación ya no espera: el informe Nº7 muestra la SALA 4 «en proceso de fabricación» (40% en noviembre, 65% previsto en diciembre) y la SALA 3 en «etapa temprana de fabricación, corte de perfiles estructurales». Se está cortando acero contra una ingeniería que nadie liberó.",
      impacto="Cualquier comentario que AESA emita ahora sobre el shelter se paga en retrabajo de estructura, no en revisión de planos. Y si el retrabajo es de estructura, las fechas objetivo de 23-04-27 y 25-03-27 —que ABB viene ratificando hace tres informes y que mejoran la contractual en 21 y 14 días— se pierden primero.",
      real="ABB pide la aprobación dentro de diciembre de 2026. La ventana real para que la aprobación no cueste retrabajo se está cerrando con el corte de perfiles de la sala 3.",
      accion="Cerrar la aprobación de la ingeniería constructiva de ambas salas en diciembre, con una única ronda consolidada de comentarios y un criterio explícito: sobre documentos ya emitidos para fabricación no se abren observaciones nuevas salvo que afecten seguridad o funcionalidad. Dejar constancia escrita de la fecha de aprobación, porque es la línea que separa el retrabajo imputable a ABB del imputable a AESA.",
      sev="ALTA"),
 dict(cod="PA-04", tit="CERRADO — La orden de compra de HIMA Argentina se colocó el 20-11-2026 y el proveedor la aceptó el 25-11",
      inter="AESA Suministros → HARG (HIMA Argentina)",
      plan="El plan original de HARG (PSCH_CPF2_Rev3) arrancaba el 14-09-2026. La OC se postergó tres veces: la Rev8 la suponía para fines de septiembre, la Rev9 para el 01-11 y la Rev13 para la semana del 16-11. Finalmente se colocó el 20-11-2026 y HIMA Argentina la aceptó el 25-11-2026.",
      riesgo="Resuelto el riesgo de colocación. Lo que queda es su consecuencia, que ya no es un riesgo sino un hecho: 72 días corridos de corrimiento sobre el plan original, contados desde la aceptación del proveedor, que es cuando queda contractualmente comprometido.",
      impacto="El cierre del alcance HARG pasa del 24-05-2027 (Rev13) al 02-06-2027, y con él el cierre del camino crítico de sistemas. Desde la Rev4, cuando el corrimiento era de 49 días, la fecha final se movió 23 días. El costo de las tres postergaciones es, medido sobre el cierre del paquete, de poco más de tres semanas.",
      real="CUMPLIDO: OC 20-11-2026, aceptación 25-11-2026. Punto cerrado.",
      accion="Pedir a HIMA Argentina, ahora que el contrato está en vigor, la reemisión del cronograma PSCH_CPF2 con fecha de arranque real, para reemplazar el corrimiento calculado por fechas del proveedor. Es el único cronograma del paquete que hoy se sostiene sobre una cuenta nuestra y no sobre un documento del proveedor. El seguimiento se traslada a PA-05.",
      sev="BAJA"),
 dict(cod="PA-05", tit="Inauco necesita los tableros de HIMA terminados el 16-02-2027 y la adecuación de HARG no puede cerrar antes del 01-03",
      inter="HPH → HARG → Inauco (base Neuquén)",
      plan="El informe Nº1 de Inauco lo fija sin ambigüedad entre sus factores potenciales de retraso: «Tableros de HIMA (marshallings finalizados). Los tableros de HIMA son necesarios para la FAT y deben estar finalizados para el inicio de la Pre-iFAT (16/02/2027)». Del otro lado, con la OC aceptada el 25-11-2026 y 72 días de corrimiento, la adecuación de HARG corre del 03-03 al 11-04-2027, su FAT del 07 al 09-05 y su IFAT del 12 al 23-05, con cierre del alcance el 02-06-2027.",
      riesgo="El desfase está cuantificado y ya no depende de una hipótesis. Con el plan vigente la adecuación termina 54 días después de la fecha en que Inauco la necesita. Y aun recuperando toda la holgura —arrancando el 18-01-2027, la semana de la apertura conjunta de los gabinetes, apenas recibidos— las seis semanas de adecuación cierran el 01-03-2027: siguen siendo dos semanas tarde. Para llegar al 16-02 habría que empezar el 05-01-2027, con los tableros todavía en aduana.",
      impacto="Tres consecuencias encadenadas. La Pre-iFAT de Inauco arrancaría sin los marshalling del SIS, es decir sin poder integrar la parte de seguridad. La FAT SIS conjunta cierra el 26-04-2027, once días antes de la propia FAT de HARG. Y los tableros se liberan el 04-05-2027, diecinueve días antes de que termine el IFAT: salen hacia el sitio antes de que el sistema de seguridad esté integralmente probado. No es un solapamiento de agendas, es una inversión del orden lógico de los ensayos.",
      real="Fecha requerida 16-02-2027 · fecha mínima alcanzable 01-03-2027 · fecha del plan vigente 11-04-2027.",
      accion="Tratarlo como una decisión de secuencia, no como un pedido a los proveedores. Tres acciones concretas: (1) adelantar la apertura e inspección conjunta de los gabinetes de HPH, hoy tentativa para la semana del 18-01, a la primera semana de enero, y arrancar la adecuación de inmediato; (2) pedir a HIMA, en el cronograma detallado que se comprometió a presentar la primera semana de enero, que la adecuación de los marshalling figure como primer frente y no detrás de la programación; (3) acordar con Inauco qué alcance de la Pre-iFAT puede ejecutarse sin los marshalling del SIS y cuál debe reprogramarse, para no descubrirlo el 16 de febrero.",
      sev="ALTA"),
 dict(cod="PA-01", tit="Nacionalización de los tableros de HPH: el destino todavía no está cerrado y la apertura conjunta es tentativa",
      inter="HPH (Alemania) → aduana → HARG / Inauco",
      plan="HPH confirmó la entrega el 15-12-2026 en condición DAP Ezeiza aeropuerto, sin desvío en ninguno de los tres tableros. El 10-12 AESA planteó a HIMA retirarlos de Ezeiza y enviarlos directamente al laboratorio de HIMA Argentina; el 16-12, en la KOM técnica, informó que estaban previstos para despacho hacia INAUCO durante esa semana. La apertura, inspección y desconsolidación conjunta de AESA, HIMA, Pluspetrol e Inauco quedó fijada como fecha tentativa para la semana del 18 de enero de 2027.",
      riesgo="Dos cosas abiertas. La primera es el destino: base Inauco en Neuquén o laboratorio de HIMA Argentina en Buenos Aires. No es un detalle logístico, define dónde se ejecutan las seis semanas de adecuación y, por lo tanto, si la adecuación puede empezar apenas los tableros salen de aduana. La segunda es el despacho en sí: el arribo cae en el receso de fin de año y la entrega es en aeropuerto, lo que apunta a carga aérea y a un trámite más rápido que un embarque marítimo, pero sin informe de HPH no hay confirmación del modo de transporte ni documentación de embarque (PA-15).",
      impacto="La apertura conjunta de enero es la primera verificación física de los tableros y el disparador de la adecuación. Cada semana que se corra se descuenta de la única holgura del camino crítico, que PA-05 ya muestra insuficiente.",
      real="Entrega DAP 15-12-2026 · apertura conjunta tentativa semana del 18-01-2027 · destino sin cerrar.",
      accion="Definir el destino esta semana y comunicarlo a HIMA e Inauco. Designar despachante, confirmar el estado del trámite y adelantar la apertura conjunta todo lo que la nacionalización permita, idealmente a la primera semana de enero. La nota de la propia minuta lo pide: hacer la inspección con anticipación suficiente para preparar ingeniería, materiales y cableados.",
      sev="ALTA"),
 dict(cod="PA-02", tit="La holgura entre la recepción de los tableros de HPH y el inicio de la adecuación es la única reserva del camino crítico",
      inter="HPH → Inauco (base Neuquén) → HARG",
      plan="AESA informó en la KOM técnica del 16-12-2026 que los tres gabinetes de HIMA Alemania estaban previstos para despacho hacia INAUCO durante esa semana, y se acordó una apertura, inspección y desconsolidación conjunta de AESA, HIMA, Pluspetrol e Inauco para la semana del 18 de enero de 2027. El Requisito 2 del cronograma de Inauco mantiene la recepción el 25-01-2027. La adecuación de HARG, con el corrimiento de 72 días, no arranca hasta el 03-03-2027.",
      riesgo="Entre la apertura conjunta y el inicio de la adecuación hay seis semanas en las que los tableros están en la base de Inauco sin que nadie los toque, con la custodia todavía sin definir entre Inauco y HARG. Queda además abierto el destino: la propuesta del 10-12 era retirarlos de Ezeiza y llevarlos al laboratorio de HIMA Argentina, mientras la KOM del 16-12 los manda a INAUCO. Son dos logísticas distintas y dos lugares distintos para hacer la adecuación.",
      impacto="Esas seis semanas son la única reserva que el camino crítico tiene sin pedirle nada a ningún proveedor, y PA-05 muestra que ni siquiera alcanzan para llegar al 16-02. Consumirlas en espera equivale a renunciar a la única recuperación posible.",
      real="Apertura conjunta tentativa: semana del 18-01-2027 · inicio de adecuación según el plan vigente: 03-03-2027.",
      accion="Cerrar el destino de los gabinetes esta semana —base Inauco o laboratorio de HIMA Argentina— y, con él, dónde se hace la adecuación. Adelantar la apertura conjunta todo lo que permita la nacionalización y encadenar la adecuación sin pausa. Definir por escrito la responsabilidad de custodia durante el período intermedio. Severidad MEDIA porque la consecuencia de fondo se sigue en PA-05: aquí lo que se administra es la custodia y el encadenamiento.",
      sev="MEDIA"),
 dict(cod="PA-03", tit="REABIERTO — La prueba de integración PCS↔PMS no se hizo: AESA la reprogramó a enero o febrero de 2027, sin fecha",
      inter="Inauco (PCS) ↔ ABB (PMS) ↔ AESA",
      plan="La prueba quedó fijada por el informe PMS Nº4 para la semana del 30-11-2026 y el informe Nº6 de ABB la movió al 16 y 17-12-2026, con la platina fabricada especialmente para el ensayo. El informe Nº1 de Inauco, del 21-12-2026, registra el resultado real: «Pruebas ABB en Buenos Aires — fecha prevista 01 y 02/12/2026 — reprogramadas por AESA para enero o febrero de 2027 (fecha a definir)».",
      riesgo="Es la tercera fecha que se cae y la primera vez que el corrimiento lo origina AESA, no un proveedor. La condición técnica que la bloquea está identificada: Inauco necesita la tabla Modbus del PMS para terminar el direccionamiento, la pidió por última vez el 10-12-2026 y fija el 31-12-2026 como plazo para recibirla. Es el mismo mapa Modbus que ABB reclama a AESA desde hace tres meses (PA-11): el ensayo está trabado por un insumo que ninguna de las dos partes tiene.",
      impacto="La prueba anticipada existía para detectar incompatibilidades de comunicación antes de las FAT. Si se corre a febrero convive con el cierre de construcción de tableros de Inauco (16-02) y con el arranque de la Pre-iFAT; si se corre más, la verificación de la comunicación PCS↔PMS queda recién en la FAT de marzo-abril, con el armado cerrado y sin margen para corregir el mapeo.",
      real="Sin fecha. La ventana declarada es enero o febrero de 2027 y la condición previa vence el 31-12-2026.",
      accion="Fijar la fecha antes de fin de año, en la misma nota en la que se entregue la tabla Modbus del PMS. Si el mapa no estuviera disponible, convocar igualmente el ensayo con alcance reducido y dejar asentado por escrito qué señales no se verifican, en lugar de postergarlo una cuarta vez.",
      sev="ALTA"),
 dict(cod="PA-06", tit="CERRADO — Los racks CPF-COM-SE3 y SE4 se entregan sin cablear porque no serán instalados",
      inter="AESA → Inauco",
      plan="La Rev14 dejaba abierto a qué provisión pasaba el rack CPF-COM-SE3, que había salido del alcance de construcción de Inauco.",
      riesgo="RESUELTO. El informe Nº1 de Inauco responde la pregunta: los sistemas SC-5 (CPF-COM-SE3) y SC-6 (CPF-COM-SE4) siguen dentro de la OC de materiales 4509023773 y se entregan el 04-05-2027 «sin cablear ya que no serán instalados». En consecuencia, sus documentos IN-DC-008, CA-PR-004 y CA-PR-005 se eliminaron del alcance documental en la Rev.1 del listado LD-001.",
      impacto="Ninguno sobre el cronograma. Los gabinetes se suministran, no se construyen ni se ensayan, y no quedan huérfanos: están en el alcance de Inauco como materiales.",
      real="Cerrado con el informe Nº1 del 21-12-2026.",
      accion="Dejar registrado en el expediente que los dos racks se reciben sin cablear y verificar que el plan de montaje de obra no los dé por instalados. Punto cerrado.",
      sev="BAJA"),
]

# ---------------- Camino crítico (Rev3) ----------------
# hitos marcados como ruta crítica en el cronograma por hitos
CP_MARK={
 ("HPH — HIMA Paul Hildebrandt (Alemania) · tableros de marshalling","Inicio de contrato / proyecto"),
 ("HPH — HIMA Paul Hildebrandt (Alemania) · tableros de marshalling","Ingeniería de detalle / especificación"),
 ("HPH — HIMA Paul Hildebrandt (Alemania) · tableros de marshalling","Fin de ingeniería / CAD — FREEZING POINT"),
 ("HPH — HIMA Paul Hildebrandt (Alemania) · tableros de marshalling","FABRICACIÓN DE LOS TABLEROS DE MARSHALLING"),
 ("HPH — HIMA Paul Hildebrandt (Alemania) · tableros de marshalling","Inspección / HW check de los 3 tableros"),
 ("HPH — HIMA Paul Hildebrandt (Alemania) · tableros de marshalling","Preparación de despacho (packing)"),
 ("HPH — HIMA Paul Hildebrandt (Alemania) · tableros de marshalling","Listo para despacho"),
 ("HPH — HIMA Paul Hildebrandt (Alemania) · tableros de marshalling","Despacho / shipping"),
 ("HPH — HIMA Paul Hildebrandt (Alemania) · tableros de marshalling","Entrega DAP Ezeiza AEROPUERTO (Argentina)"),
 ("HPH — HIMA Paul Hildebrandt (Alemania) · tableros de marshalling","Nacionalización / despacho de aduana + transporte a base Inauco"),
 ("HPH — HIMA Paul Hildebrandt (Alemania) · tableros de marshalling","APERTURA, INSPECCIÓN Y DESCONSOLIDACIÓN CONJUNTA (AESA / HIMA / PPSA / Inauco)"),
 ("HPH — HIMA Paul Hildebrandt (Alemania) · tableros de marshalling","RECEPCIÓN DE TABLEROS EN BASE INAUCO"),
 ("HARG — HIMA Argentina · ingeniería, programación y FAT","COLOCACIÓN DE LA OC POR AESA"),
 ("HARG — HIMA Argentina · ingeniería, programación y FAT","ACEPTACIÓN DE LA OC POR EL PROVEEDOR"),
 ("HARG — HIMA Argentina · ingeniería, programación y FAT","KOM TÉCNICA / DE INGENIERÍA"),
 ("HARG — HIMA Argentina · ingeniería, programación y FAT","CRONOGRAMA DETALLADO DEL PROVEEDOR"),
 ("HARG — HIMA Argentina · ingeniería, programación y FAT","Documentación HARG — Doc. 1 (HW y otros)"),
 ("HARG — HIMA Argentina · ingeniería, programación y FAT","Programación HARG — Recurso 1"),
 ("HARG — HIMA Argentina · ingeniería, programación y FAT","Adecuación de tableros marshalling (INTERFASE Inauco)"),
 ("HARG — HIMA Argentina · ingeniería, programación y FAT","FAT"),
 ("HARG — HIMA Argentina · ingeniería, programación y FAT","IFAT (Recursos 1 y 2)"),
 ("HARG — HIMA Argentina · ingeniería, programación y FAT","ENTREGA DEL ALCANCE HARG (IFAT + documentación)"),
 ("Inauco — PCS / SCADA / Comunicaciones","REQ 2 — Recepción tableros HIMA en base Inauco (insumo HPH)"),
 ("Inauco — PCS / SCADA / Comunicaciones","Fin de configuración de PLC, comunicaciones y SCADA"),
 ("Inauco — PCS / SCADA / Comunicaciones","TABLEROS DE HIMA TERMINADOS — condición para la Pre-iFAT"),
 ("Inauco — PCS / SCADA / Comunicaciones","PRE-iFAT INTERNA (pruebas integradas previas a la FAT con el cliente)"),
 ("Inauco — PCS / SCADA / Comunicaciones","FAT SIS — integración con HIMA (Inauco Neuquén)"),
 ("Inauco — PCS / SCADA / Comunicaciones","LIBERACIÓN Y ENTREGA DE TABLEROS (camión de AESA, Inauco Neuquén)"),
}
# cadena crítica explícita: (Nº, proveedor, actividad, ini, fin, predecesor, nota)
CADENA=[
 (1,"HPH","Inicio de contrato / proyecto",D(2026,7,10),D(2026,7,10),"—","Arranque de la provisión que gobierna la cadena"),
 (2,"HPH","Ingeniería de detalle / especificación",D(2026,8,17),D(2026,9,11),"1",""),
 (3,"HPH","Fin de ingeniería / CAD — FREEZING POINT",D(2026,9,18),D(2026,9,18),"2","Cierra ingeniería; habilita fabricación"),
 (4,"HPH","Fabricación de tableros de marshalling",D(2026,9,21),D(2026,11,6),"3","ESD/F&G y PSS 07A/07B"),
 (5,"HPH","Hardware fabricado y probado (test de fábrica)",D(2026,11,6),D(2026,11,6),"4","FAT integrada a fabricación"),
 (6,"HPH","Preparación de despacho / listo para despacho",D(2026,11,9),D(2026,11,20),"5",""),
 (7,"HPH","Despacho / shipping (Alemania → Argentina)",D(2026,11,23),D(2026,12,14),"6",""),
 (8,"HPH","Entrega DAP Ezeiza (Argentina)",D(2026,12,15),D(2026,12,15),"7","⚠ PA-01"),
 (9,"HPH","Nacionalización / despacho de aduana + transporte a base Inauco",D(2026,12,15),D(2027,1,25),"8","⚠ PA-01 — mín. 3-4 semanas. Con la adecuación corrida al 03/03/27, hay 5 semanas de espera"),
 (10,"HPH→Inauco","APERTURA E INSPECCIÓN CONJUNTA + RECEPCIÓN EN BASE INAUCO",D(2027,1,18),D(2027,1,25),"9","⚠ PA-01 / PA-02 — apertura conjunta AESA/HIMA/PPSA/Inauco acordada en la KOM del 16-12 para la semana del 18-01-27 (tentativa). Destino sin cerrar"),
 (11,"AESA→HARG","COLOCACIÓN DE LA OC DE HIMA ARGENTINA",OC_HARG,ACEPT_HARG,"—","✔ CUMPLIDO — OC colocada el 20-11-26 y ACEPTADA por el proveedor el 25-11-26. PA-04 cerrado"),
 (12,"HARG","Inicio de trabajos HARG — documentación y programación (R1 y R2)",SH(D(2026,9,14)),SH(D(2027,1,29)),"11","Corrido +72 días desde la aceptación de la OC: 25/11/26 al 11/04/27"),
 (13,"HARG","Adecuación de tableros de marshalling (6 semanas)",SH(D(2026,12,21)),SH(D(2027,1,29)),"10, 12","⚠ PA-05 — 03/03 al 11/04/27: termina 54 DÍAS DESPUÉS del 16/02/27 en que Inauco los necesita terminados"),
 (14,"Inauco","Configuración de PLC, comunicaciones y SCADA (SCADA 64% · PLC 45%)",D(2026,8,26),D(2027,3,23),"10","Freezing point de configuración VENCIDO el 07/12/26 — ⚠ PA-16"),
 (15,"Inauco","PRE iFAT (integración interna Inauco)",D(2027,2,16),D(2027,3,23),"14","⚠ PA-05 — REQUIERE los tableros de HIMA TERMINADOS el 16/02/27: no los va a tener"),
 (16,"HARG","FAT",SH(D(2027,2,24)),SH(D(2027,2,26)),"13","⚠ PA-05 — 07-09/05/27: cae 11 días DESPUÉS del cierre de la FAT SIS conjunta"),
 (17,"Inauco","FAT CON EL CLIENTE — PCS + Comunicaciones",D(2027,3,29),D(2027,4,22),"15","Ventana confirmada por el crono. PG-002 Rev.0"),
 (18,"Inauco","FAT SIS (conjunta HARG / HPH / Inauco)",D(2027,3,29),D(2027,4,26),"15","⚠ PA-05 — se cerraría SIN el alcance HARG validado: la FAT de HARG es 11 días posterior"),
 (19,"HARG","IFAT (Recursos 1 y 2)",SH(D(2027,3,1)),SH(D(2027,3,12)),"16","⚠ PA-05 — 12 al 23/05/27: termina 27 días después de la FAT SIS"),
 (20,"Inauco","Configuraciones post-FAT",D(2027,4,23),D(2027,5,4),"17, 18",""),
 (21,"Inauco","LIBERACIÓN / ENTREGA DE TABLEROS (camión de AESA)",D(2027,5,4),D(2027,5,4),"20","⚠ PA-05 — 29 días ANTES del cierre del alcance HARG"),
 (22,"HARG","ENTREGA DEL ALCANCE HARG (IFAT + documentación)",SH(D(2027,3,12)),SH(D(2027,3,22)),"19","HITO FINAL DEL CAMINO CRÍTICO — 02-06-2027, sin cambio respecto de la Rev14. Sujeto al cronograma que HIMA presenta en enero"),
]
# ---------------- Informe de avance a SEP-2026 (Rev7) ----------------
# ABB PMS — informe Nº 5 (E-2611027, 30-10-2026): avance físico ponderado por especialidad
PMSK="ABB — PMS (Power Management System)"
# ABB SALAS — informe de avance Nº6 (R-2631036_A, 04-11-2026): avance ponderado por paquete
AVANCE_SALAS=[  # (paquete, oct-26 previsto Nº6, nov-26 informe Nº7, dic-26 previsto Nº7, estado físico declarado)
 ("Tableros CCM MNS III — 102-CCM-005/6/7","69%","84%","100%","CCM-005 fabricado con FAT APROBADA · CCM-006 fabricado, en ensayos internos · CCM-007 en proceso final"),
 ("Tableros de media tensión UNIGEAR — 102-TGMT-001/2","45%","95%","100%","AMBOS FABRICADOS con FAT APROBADA (30/11-04/12, Sorocaba)"),
 ("Tableros auxiliares de distribución","75%","87%","100%","Fabricación al 60%; cierre y FAT 15-16/12 en AMBA"),
 ("Sistema UPS y baterías","54%","79%","90%","Fabricado · FAT realizada 18-20/11 CON OBSERVACIONES en proceso de resolución — PA-22"),
 ("Variadores de velocidad de BT — 102-DP-VFD-24210A/B/C","71%","92%","98%","Fabricación 100% · transporte marítimo al 80%"),
 ("Variadores de velocidad de MT — 102-DP-VFD-23310A/B/C","71%","92%","98%","Fabricación 100% · transporte marítimo al 80%"),
 ("Sala eléctrica 3 (shelter)","34%","43%","49%","ETAPA TEMPRANA de fabricación: corte de perfiles estructurales. Recepción de materiales 60%, fabricación 0% (10% en dic)"),
 ("Sala eléctrica 4 (shelter)","49%","52%","63%","EN PROCESO de fabricación. Recepción de materiales 50%, fabricación 40% (65% en dic)"),
 ("Ductos de barras — 102-DB-005/006/007 A/B","15%","24%","30%","Diseño 3D avanzado · ingeniería 80% · ingeniería básica EMITIDA PARA APROBACIÓN de AESA. Fabricación 0%"),
]
# previsión de fechas y lugares de FAT (informe Nº6 + prueba de integración del informe PMS Nº5)
FAT_PREV=[
 ("Sistema UPS y baterías","Argentina","18/11/2026","20/11/2026","Santa Fe — APROBADA CON COMENTARIOS · observaciones en proceso de resolución (PA-22)"),
 ("Tableros TGMT (media tensión)","Brasil","30/11/2026","04/12/2026","Sorocaba — APROBADA (los dos tableros)"),
 ("Tableros CCM","Brasil","30/11/2026","12/12/2026","Sorocaba — 102-CCM-005 APROBADA · 006 y 007 programadas"),
 ("Tableros auxiliares","Argentina","15/12/2026","16/12/2026","AMBA — Buenos Aires · pendiente"),
 ("Maqueta integrada PMS / CCM / PCS — CPF2","Argentina","a definir","—","Buenos Aires · NO SE EJECUTÓ el 16-17/12: AESA la reprogramó a enero o febrero de 2027, sin fecha. Requiere la tabla Modbus del PMS (PA-03)"),
 ("FAT parcial — transformadores CAT Miron","Argentina","02/12/2026","—","Solicitada por el proveedor el 02-12-26 · alcance parcial sin definir (PA-23)"),
 ("Sala eléctrica #4 (shelter completo)","Argentina","22/02/2027","26/02/2027","Mendoza — Argentina · protocolos FAT aprobados"),
 ("Sala eléctrica #3 (shelter completo)","Argentina","29/03/2027","02/04/2027","Mendoza — Argentina · protocolos FAT y PIE aprobados"),
 ("Apertura e inspección conjunta de los gabinetes de HPH","Argentina","18/01/2027","22/01/2027","Base Inauco (Neuquén) o laboratorio de HIMA Argentina · AESA + HIMA + PPSA + Inauco · FECHA TENTATIVA (PA-01)"),
 ("Pre-iFAT interna de Inauco","Argentina","16/02/2027","23/03/2027","Neuquén · REQUIERE los tableros de HIMA terminados y los equipos de PPSA y de terceros confirmados (PA-05)"),
 ("FAT PCS + comunicaciones — Inauco","Argentina","29/03/2027","22/04/2027","Neuquén · witness AESA y PPSA · procedimientos de tableros ya aprobados; el de SCADA se emite en feb-27"),
 ("FAT SIS — integración con HIMA","Argentina","29/03/2027","26/04/2027","Neuquén · requiere presencia de HIMA y los marshalling adecuados (PA-05)"),
]
# órdenes de compra de ABB a subproveedores (informe Nº6)
SUBPROV=[
 ("4500407392","Salas eléctricas 3 y 4","18/05/2026","Bottino","Argentina","14/05/27 y 08/04/27"),
 ("4500407396","Tableros auxiliares","18/05/2026","Mehcco","Argentina","28/01/2027"),
 ("4500407468","Sistema UPS y baterías","19/05/2026","KMT","Argentina","27/11/2026 — fabricado · FAT con observaciones"),
 ("4700201354","EAE (ductos de barras)","16/05/2026","EAE","Turquía","tbd — SIN COMPROMETER (3.er mes)"),
 ("4700201355","Tableros de media tensión","16/05/2026","BRABB","Brasil","27/11/2026 — fabricados y con FAT aprobada"),
 ("4700201478","Tableros CCM","19/05/2026","BRABB","Brasil","25/01/2027"),
 ("4700201819","Variadores de baja tensión","26/05/2026","FIABB","Finlandia","06/11/2026 — CUMPLIDA · en tránsito marítimo (80%)"),
 ("4700201626","Variadores de media tensión","22/05/2026","CNABB","China","06/11/2026 — CUMPLIDA · en tránsito marítimo (80%)"),
]
INAUCO_TXT=[
 ("Identificación","Informe de avance de la provisión Nº 1 (C5155 - 129-008), emitido el 21-12-2026, período 28-07-2026 al 18-12-2026. Es el PRIMER INFORME DE TODA LA GESTIÓN: cubre los cinco meses transcurridos desde la recepción de la orden de compra. Provisión: sistema de control (DCS), SCADA y comunicaciones OT. OC AESA 4509023773 (materiales, USD 439.776) y 4900122132 (servicios, USD 452.515), sobre la oferta OFT-128-008 Rev.3 técnica y Rev.5 comercial."),
 ("Alcance","Materiales: SC-1 y SC-2 sistemas de control CPF2-PCS-SC-07a y 07b · SC-3 comunicaciones PMS redundante más skids · SC-4, SC-5 y SC-6 comunicaciones CPF-COM-07, CPF-COM-SE3 y CPF-COM-SE4 · SC-7 kit de repuestos para PEM. Servicios: ingeniería del sistema de control, configuración y FAT del sistema integral, de telesupervisión y de comunicaciones, pruebas PMS en Buenos Aires y curvas de bomba Flowserve en PLC y SCADA."),
 ("Lo cumplido en el período","Ingeniería de tableros completa, en Rev.0 y aprobada para construcción. Hardware crítico recibido en plazo e inspeccionado por AESA en la base de Neuquén el 27-11-2026 con resultado satisfactorio. Repuestos entregados el 04-12-2026 en la Base Operativa Centenario. Configuración de SCADA al 64% y de PLC al 45%. Certificación: 74% de la OC de materiales (USD 327.139,20) y 18% de la de servicios (USD 82.747,57)."),
 ("Ingeniería — el dato grueso","Entre el 21-08 y el 20-11-2026, INAUCO emitió 83 revisiones de 38 documentos en 13 envíos (TR-0000 a TR-0013) y AESA devolvió 29 (VE-TE-TR-0001 a TR-0029). Promedio: 2,2 revisiones por documento. De los 38 documentos con Rev.0 prevista al cierre, 36 están en Rev.0 o superior (95%) y 36 cuentan con aprobación: 23 APR, 12 AOM y 1 ACO. Varios se emitieron antes de lo previsto: el listado de asignaciones de I/O con cuatro semanas de anticipación, los diagramas de conexionado de Remota 5 y PCS-600 y el cronograma de fabricación con tres, y los procedimientos FAT y SAT con una."),
 ("El hito del período","La ingeniería para construcción de los tableros 7A, 7B y COM-07 se emitió en Rev.0 el 20-11-2026, en la fecha prevista, y AESA la aprobó con observaciones menores entre el 9 y el 11-12-2026, devolviéndola el 14-12 con el transmittal VE-TE-TR-0028. Con eso queda cumplido el Requisito 3 del cronograma. El ciclo de revisión fue rápido del lado del proveedor: entre la devolución de la Rev.B y la emisión de la Rev.0 pasaron de 1 a 3 días hábiles."),
 ("Hardware crítico y repuestos","El hardware ControlLogix 1756, las interfaces 1492 y los switches Stratix llegaron dentro del plazo del Requisito 6 (26-11-2026) y fueron inspeccionados por AESA el 27-11 (remitos 1-5730, 1-5732, 1-5736, 1-5737 y 1-5738), con resultado satisfactorio, y certificados al 70%. Los repuestos recomendados se entregaron el 04-12-2026 en la Base Operativa Centenario, recibidos por A-Evangelista S.A. (remitos 1-5758 y 1-5759), y se certificaron al 100%. La demora de ocho días respecto del 26-11 previsto se debió a que AESA tenía que confirmar el lugar de recepción."),
 ("SCADA — 64%","Al 04-12-2026, 35 pantallas de proceso superan el 80% y 27 de ellas llegan al 90% o más, nivel en el que sólo resta completar la navegación entre ventanas. Las áreas más avanzadas son la entrada a planta (slug catcher y gathering de gas EPF, esta última al 100%), la estabilización de condensado de la Unidad 260, los compresores de los skids 291 y 292, el hot oil, la generación eléctrica y los servicios auxiliares. LAS PANTALLAS DE SEGURIDAD ESTÁN PENDIENTES: dependen de la documentación de HIMA."),
 ("PLC — 45%","Está desarrollada la estructura general del programa a partir del listado de señales y los P&ID, con los bloques de tratamiento de entradas y salidas analógicas y digitales y de lazos PID. El desarrollo avanza sobre los trenes similares a los existentes, con filosofías de operación equivalentes, y con el mismo criterio sobre las lógicas de los equipos de ABB. La parte del PCS correspondiente a los equipos de FLOWSERVE REQUIERE LA FILOSOFÍA DE OPERACIÓN, solicitada a AESA en reuniones previas y todavía pendiente."),
 ("Fabricación","Se completaron en taller, para los tres tableros, las dos actividades iniciales del cronograma de construcción: «Estudio y revisión de ingeniería» y «Recepción y verificación de materiales». En el CPF-COM-07 estaban previstas para el 22 y el 25-01-2027 y se completaron antes. Para el próximo período el informe declara la continuación de la fabricación de los tableros 7A y 7B, con 40 y 30 DÍAS HÁBILES de construcción respectivamente — más que los 30 y 20 que figuraban en el cronograma PG-002. Ver PA-25."),
 ("Las pruebas con ABB no se hicieron","«Pruebas ABB en Buenos Aires — fecha prevista 01 y 02/12/2026 — reprogramadas por AESA para enero o febrero de 2027 (fecha a definir)». Es la tercera fecha que se cae, y la primera vez que el corrimiento lo origina AESA. Para tener el direccionamiento finalizado antes de esas pruebas, INAUCO requiere la tabla Modbus del PMS, solicitada por última vez el 10-12-2026, antes del 31-12-2026. Ver PA-03."),
 ("Factores potenciales de retraso que declara el proveedor","Cinco: (1) las OC de los adicionales 1 y 2, cuyas barreras deben comprarse y recibirse antes del montaje del tablero 7A; (2) la información de ingeniería del cliente —filosofía de operación, databook de vendors, documentación de HIMA y listado de alarmas—, con el freezing point de configuración ubicado 16 semanas antes de la iFAT, alrededor del 07-12-2026, ya vencido; (3) los tableros de HIMA, que deben estar finalizados para el inicio de la Pre-iFAT el 16-02-2027; (4) la información de ABB, en especial la tabla Modbus, antes del 31-12-2026; (5) la disponibilidad de los equipos de Pluspetrol y de terceros para la FAT, a confirmar antes del 16-02-2027."),
 ("Adicionales sin orden de compra","Tres cotizaciones presentadas y ninguna con OC: P00208-SRL del 29-10-2026 (nuevos templates para bombas, con desarrollo, pre-FAT, validación con Pluspetrol e ingeniería del faceplate dinámico), P00209-SRL del 30-10-2026 (cinco barreras de seguridad intrínseca FEMA I3D en el tablero 7A para los caudalímetros Propak, más dos de repuesto, con ingeniería sobre cuatro documentos y montaje) y P00214-SRL del 13-11-2026 (siete barreras y consumibles). Fecha límite declarada: 31-12-2026. Ver PA-25."),
 ("Alcance documental — qué cambió","Respecto del listado de Pluspetrol para cotización (016-107-I-LD-CPF2 Rev.1), el LD-001 Rev.1 incorporó los documentos de las Remotas 2, 3, 4 y 5, el plan de inspección y ensayos, el cronograma de fabricación, la tabla de IP y los certificados de materiales y calidad; desdobló los documentos de la Remota 7 en 7A y 7B; y unificó los listados de asignaciones de las Remotas 5, 6 y 7 y del PCS-600 en el IN-LS-001. En sentido inverso, ELIMINÓ los documentos de los gabinetes CPF-COM-SE3 y CPF-COM-SE4 (IN-DC-008, CA-PR-004 y CA-PR-005), porque esos dos racks se entregan sin cablear: no serán instalados. Cierra PA-06."),
 ("Fechas contractuales — sin desvío","Los cinco equipos (CPF2-PCS-SC-07a, 07b, CPF-COM-07, CPF-COM-SE3 y CPF-COM-SE4) mantienen la fecha contractual y la fecha objetivo el 04-05-2027, con cero días de desvío, sobre camión de AESA en la base de INAUCO en Neuquén. Después de esa fecha: ingeniería en Rev.CAF el 21-05-2027, inicio de tareas en yacimiento el 18-05-2027 y Data Book conforme a obra el 18-06-2027."),
 ("Certificación","Materiales (OC 4509023773): Mat.1 Rev.1 por USD 262.819,20 emitida el 26-11-2026, HES el 16-12, y Mat.2 por USD 64.320,00 emitida el 26-11, HES el 11-12. Servicios (OC 4900122132): Serv.1 por USD 54.772,88 del 01-10-2026 y Serv.2 por USD 27.974,69 del 17-11-2026. Quedan por delante Mat.3 (USD 93.864,00 contra FAT finalizada, may-27), Mat.4 (USD 18.772,80 contra cierre de documentación final, jun-27) y las certificaciones mensuales de servicios Serv.3 a Serv.9, todas «a definir según avance»."),
]
HARG_TXT=[
 ("Identificación","Reuniones de lanzamiento de la OC 4900123904, «Servicios asociados al sistema de seguridad», proyecto C5155 CPF2. La nota de pedido la envió AESA Compras el 20-11-2026 pidiendo confirmar recepción y aceptación; HIMA Argentina confirmó el 25-11-2026 y anunció la emisión del Order Confirmation formal con el cronograma actualizado, referido a los términos ya negociados para la orden de hardware del mismo proyecto."),
 ("Alcance contratado","Configuración de la aplicación SIS · elaboración de documentación · adecuación de los tableros marshalling FGS/ESD-MC-007A, PSS-MC-007A y PSS-MC-007B · modificaciones de los tableros existentes CPF-PSS-SC-06A y CPF-PSS-MC-06A · ejecución de pruebas FAT de hardware, FAT de software e iFAT · asistencia durante el SAT y la puesta en marcha · entrega de la documentación final del proyecto. HIMA confirmó además que la adecuación de canalizaciones, la adecuación de cableado interno y peinado y los ajustes de identificación de borneras y conductores están INCLUIDOS en el alcance de fabricación y adecuación de los tres marshalling."),
 ("Las reuniones","KOM administrativa el 15-12-2026 y KOM técnica y de ingeniería el 16-12-2026, con participación de Pluspetrol. El 21-12-2026 se realizó una segunda reunión técnica dedicada a revisar los gabinetes uno por uno. HIMA había pedido el 10-12 postergar ambas KOM hasta recibir la orden de compra pendiente, «de manera de poder realizar el lanzamiento del proyecto con la totalidad del alcance contractual confirmado»; AESA resolvió no retrasarlas y dejar asentados los puntos que quedan en condición de HOLD. Ver PA-26."),
 ("Ingeniería y documentación","HIMA solicitó las últimas revisiones disponibles de las matrices de causa y efecto, los listados de entradas y salidas, los listados de cables, los diagramas de conexionado, las asignaciones de señales y las especificaciones técnicas del sistema de seguridad. AESA definió usar la codificación del proyecto CFP2 manteniendo la trazabilidad con los códigos anteriores, evaluar el uso de doble portada y coordinar el criterio con Control Documental de AESA y de Pluspetrol. Observación de Pluspetrol: evitar la generación de documentos duplicados que produzcan inconsistencias en las revisiones vigentes."),
 ("Documentación a enviar — seis de diez en elaboración","La lista que AESA armó el 16-12 incluye: planilla de reservas Rev.6 del 09-12-26 · compilado de P&IDs CPF2 Rev.1 · ACAL-00102-DC-K-0002 y -0003, diagramas de conexionado de campo PSS y ESD (Rev.0 EN ELABORACIÓN) · ACAL-00102-LI-K-0002, listado de alarmas (Rev.0) · ACAL-00102-LS-K-0001, lista de I/O (Rev.1 EN ELABORACIÓN) · ACAL-00670-DC-K-0002, conexionado de Generación (Rev.A) · ACAL-00670-LS-K-0001, I/O de Generación (Rev.1 EN ELABORACIÓN) · y las matrices causa-efecto ACAL-00100-GA-Y-0001 de CPF, -0002 de EPF y ACAL-00670-GA-Y-0001 de Generación (Rev.1 EN ELABORACIÓN). Ver PA-28."),
 ("Cronograma","AESA pidió a HIMA la actualización del cronograma, con las fechas requeridas por el proyecto, los hitos críticos de disponibilidad de equipos y la priorización de las intervenciones vinculadas con el paro de febrero. HIMA se comprometió a presentar un cronograma detallado —ingeniería, documentación, apertura y adecuación de gabinetes, FAT y liberación— hacia fines de diciembre de 2026 o, como máximo, durante la primera semana de enero de 2027, priorizando la FAT de hardware para no demorar las actividades de campo y continuando en paralelo con el desarrollo del software. Se acordó evaluar eventuales ajustes de la iFAT, inicialmente proyectada entre fines de abril y mayo, siempre que no afecten los hitos principales."),
 ("Gabinetes de HIMA Alemania","AESA informó que los tres gabinetes provenientes de HIMA Alemania estaban previstos para despacho hacia INAUCO durante la semana del 16-12. Se acordó organizar una visita conjunta de AESA, HIMA, Pluspetrol e INAUCO para realizar la apertura, inspección y desconsolidación, verificar los trabajos de adecuación y definir su secuencia, con fecha tentativa la semana del 18 de enero de 2027. La minuta aclara: realizar la inspección con suficiente anticipación para permitir la preparación de ingeniería, materiales y cableados necesarios. Queda abierta la alternativa planteada el 10-12 de retirarlos de Ezeiza y enviarlos al laboratorio de HIMA Argentina. Ver PA-01."),
 ("Reservas existentes","Se analizaron las alternativas para conectar nuevas señales en los gabinetes existentes. HIMA pidió utilizar preferentemente las reservas y borneras existentes, evitando modificaciones innecesarias en los tableros, y se acordó verificar en cada gabinete los problemas de espacio, las modificaciones adicionales de cableado, los riesgos sobre instalaciones actualmente operativas y la mayor cantidad de trabajos durante el paro. AESA revisará cada gabinete individualmente considerando las necesidades de conexión de los multipares provenientes de campo."),
 ("Paro de planta de febrero de 2027","AESA planteó la necesidad de intervenir instalaciones existentes, particularmente los shelters 4 y 5, para incorporar nuevas señales y conexiones: aprovechar el paro para instalar las borneras y conectar los cables multipares, evaluar completar también los conexionados internos y priorizar la ingeniería correspondiente para ejecutar la mayor cantidad posible de tareas durante el paro. HIMA respondió que las actividades no estaban completamente identificadas dentro del alcance inicialmente considerado, que necesita conocer el detalle de las intervenciones solicitadas y que completar todas las modificaciones antes de febrero podría resultar difícil debido a los tiempos de ingeniería y materiales. Ver PA-27."),
 ("Reunión técnica 2 — los ocho gabinetes","MC-02/MC-02A: incorporación de señales, borneras, reservas y alimentaciones; falta confirmar distribución y asignaciones. MC-04: nuevas señales, cableado y conexionado interno; falta validar la solución técnica. MC-06: nuevas tarjetas, borneras y cruzadas internas; falta definir disposición y conexionado. MC-01 (ESD): señales ESD y asignaciones de canales; falta confirmar asignaciones. PCS Shelter 2: se indicó que las señales corresponderían al sistema ESD y que no sería necesario modificar el PCS; falta confirmarlo con la revisión definitiva del listado de señales. ESD Shelter 2: incorporación de señales y reservas; falta validar el conexionado. ESD Shelter 6: señales analógicas y adecuaciones internas; falta confirmar la configuración. SC/Rack 7: montaje, comunicaciones e integración; falta definir la secuencia de implementación. Se destacó la importancia de disponer del Rack 7 para determinadas actividades de comisionado previas al paro de planta."),
 ("Las diecisiete intervenciones","Dentro del paro (5): T-K-230008 señales analógicas PSS-004, conexionado de MIPA23010 en CPF-PSS-MC-04A · T-K-230009 entradas y salidas digitales PSS-004, multipar MIPD23010 en CPF-PSS-MC-04A · T-K-230010 entradas analógicas ESD-004, instrumentos de F&G en CPF-ESD-MC-04A · T-K-910012 salidas digitales USS-005, MIUD-99010 en CPF-USS-MC-05A · T-K-910011 entradas analógicas USS-005, par simple C-PIT-91025 en la bornera frontera C-TIT-97012 (desconectada) de CPF-USS-MC-05A. Fuera del paro (12): entradas y salidas en CPF-ESD-MC-001, CPF-ESD-MC-02A, CPF-ESD-MC-04A, CPF-USS-MC-05A, CPF-PSS-MC-06A y CPF-ESD-MC-06A, más las señales de la zona de Generación."),
 ("La decisión que se repite diecisiete veces","En cada gabinete hay que resolver lo mismo: si se monta bornera frontera de campo o no. Si se monta, HIMA debe proveer los bornes y realizar el cross wiring interno; si no se monta, el multipar de campo se conecta directamente en la bornera spare indicada para cada caso. El relevamiento de AESA de septiembre de 2025 muestra que los gabinetes tienen espacio para agregar borneras frontera, pero que queda poco espacio para el cableado. Para los instrumentos de F&G se suma la conversión del conexionado de cuatro hilos a tres hilos con barreras —ya provistas por HIMA, junto con las modificaciones de cableado en CPF-ESD-MC-02A y CPF-ESD-MC-04A— y la verificación de disponibilidad de ETAs."),
 ("Zona de Generación — gabinete 600-SSS-MC-001","Las reservas asociadas al sistema de seguridad de Generación están pendientes de definición de Pluspetrol desde el 30-01-2026, con cuatro pedidos sin respuesta (30-01-26, 15-04-26 con la planilla Rev.3, 01-07-26 con la Rev.4 y 09-12-26 con la Rev.6). AESA dejó constancia de que no está considerando la compra de hardware para ese gabinete ni ningún servicio de adecuación: sólo se adquieren los aisladores galvánicos para los detectores de gas y llama de la zona. La verificación de Pluspetrol del 14-12-2026 confirma que hay reservas de I/O y que las FTA están conectadas con los módulos, pero que faltan los bornes de marshalling para los multicables de campo, que no existe cableado de cruzada entre las FTA y las borneras de campo y que no hay alimentaciones suficientes para los cinco transmisores AT que deben instalarse. Ver PA-29."),
]
CAT_TXT=[
 ("Identificación","Acta de inspección IN-FC-CAT-19082-261021 del 21-10-2026 (formulario AESA FGE-CA-039 Rev.2). Proveedor CAT Transformadores, obra 5155, orden de compra 4509019082. Inspector: Ing. Felice Corrao; por el proveedor, Fernando Jelicich. El cliente final no firmó el acta."),
 ("Resultado","Primera visita de inspección a planta. Fase: PROCESO DE FABRICACIÓN. Estado: «Otros» — no se emite dictamen de liberación. SIN informe de no conformidades. Provisión NO liberada y orden NO completa, como corresponde a una visita de seguimiento con la fabricación en curso."),
 ("Alcance confirmado","13 transformadores más 3 LOTES DE REPUESTOS para 2 años de operación (ítems 10, 120 y 160), que no figuraban en el cronograma ejecutivo. Once unidades son SECAS CABINADAS y dos —los elevadores de 2.000 kVA 0,4/13,86 kV YND11 de la OT 5212, máquinas 3497 y 3498— son EN BAÑO DE ACEITE. Números de máquina: 3489-3492 (OT 5209), 3493-3494 (OT 5210), 3495-3496 (OT 5211), 3497-3498 (OT 5212) y A7546-A7548 (OT 5213)."),
 ("Acopio verificado","En el depósito de materias primas se observó el acopio de foils de aluminio y de resina de dos componentes ya asignados a esta orden de compra. A pedido de la inspección se obtuvieron los certificados de calidad de origen de las tres materias primas principales: chapa de FeSi (Legnano Teknoelectric, según EN10107 e IEC60404), foils de aluminio y resina bicomponente (Krempel DMR 9230 RF, lote 019/26, aprobada en laboratorio)."),
 ("Fabricación de núcleos tercerizada","Todo el proceso de fabricación de núcleos a partir de láminas de FeSi se terceriza en una empresa afín a CAT ubicada en Villa Martelli: allí se cortan las chapas y se conforman los núcleos ventana, que luego se llevan a la planta de CAT para el armado de bobinas, yugos de cierre y cabinados. El acta deja constancia de que ese taller será objeto de inspección en futuras visitas. Ver PA-17."),
 ("Factor favorable","Las bobinas de los transformadores de distribución de 1,6 / 2 y 2,5 MVA están en buena medida en condición de stock permanente, lo que agiliza los tiempos de fabricación de las OT 5209, 5210 y 5211 — los tres lotes que concentran 8 de los 13 transformadores."),
 ("Plan de inspección y ensayos","Se adjunta el PIE 5155-00-0022-VE-CA-PE-001 Rev.A (01-09-2026) con 14 PUNTOS DE RETENCIÓN OBLIGATORIOS para el cliente, con 10 días de aviso previo: control dimensional, verificación de accesorios y dimensión final documentada; nueve ensayos eléctricos (control de instrumentos, resistencia óhmica, resistencia de aislación, tensión aplicada, tensión inducida, relación de transformación y grupo de conexión, pérdidas en vacío y corriente de excitación, pérdidas y tensión de cortocircuito, y ensayo del conmutador); marcación de puntos de izaje, control de marcación y preparación para el despacho; y los protocolos de ensayo de la documentación final. Ver PA-09."),
 ("Cronograma adjunto","El acta acompaña el cronograma de fabricación 5155-00-0022-VE-CO-PG-001 Rev.A. Se compararon sus barras y porcentajes contra la emisión del 29-09-2026 ya incorporada en la Rev6 y son IDÉNTICOS: no hay cambios de fecha en ninguna de las cinco órdenes de trabajo."),
]
HPH_TXT=[
 ("Identificación","Supplier Progress Report Nº 01 (plantilla AESA AC-PR-2026-002 Rev.3), emitido el 15-10-2026 por Frédéric Plounévez, Project Manager. Proveedor: HIMA Paul Hildebrandt GmbH. PO/NP 4509010341. Período informado: 01-08-2026 a 30-10-2026. Alcance: tableros de marshalling CPF-ESD-MC-07A, CPF-PSS-MC-07A y CPF-PSS-MC-07B."),
 ("Hito del período","FABRICACIÓN DE LOS TRES TABLEROS DE MARSHALLING COMPLETADA. El material de la orden de compra principal fue entregado. La orden ampliada se procesó y el material adicional quedó reservado en el ERP de HPH. El plan preveía fabricar hasta el 06-11-26: hay unas 3 semanas de adelanto."),
 ("Estado contractual","Entrega el 15-12-2026 en condición DAP (Incoterms 2020) EZEIZA AEROPUERTO, Argentina. Los tres tableros tienen fecha contractual igual a fecha objetivo: SIN DESVÍO declarado. La entrega en aeropuerto apunta a carga aérea, pero el informe no confirma el modo de transporte."),
 ("Ingeniería y documentación","Estado general 80%. No hay documentos vencidos de emisión ni documentos devueltos por AESA con comentarios a reemitir. A emitir en el próximo período: los tres diagramas de conexionado (DC-001/002/003 Rev.0) el 21-10-26, y el cronograma de ingeniería y suministro, los dos cálculos de consumo y disipación térmica (ESD&FGS y PSS) y los procedimientos de FAT y SAT el 30-10-26. En revisión de AESA desde el 23-10-26: cronograma de ingeniería y suministro Rev.A y cálculo térmico ESD&FGS Rev.A."),
 ("Inspecciones","Inspección de los tres tableros prevista para la SEMANA 44 o 45 de 2026 (26-10 al 08-11-26), sin fecha confirmada ni resultado. Se suma un «remote HW check» con fecha a definir."),
 ("Actividades del próximo período","Finalizar la emisión de los documentos de ingeniería y definir la fecha del remote HW check."),
 ("Factores potenciales de retraso","HPH no declara ninguno (sección 6 del informe en blanco)."),
 ("Temas pendientes prioritarios","Único pendiente, imputado a AESA: LETTER OF CREDIT de la orden de compra ampliada, con plazo solicitado el 30-10-2026. Ver PA-14."),
 ("Lo que el informe NO reporta","La sección «Release and Dispatch» está en blanco: no hay plan de liberación, packing, modo de transporte ni agente de carga. La tabla de certificaciones tampoco tiene hitos ni montos cargados. Ver PA-15."),
 ("Oportunidad","Con la fabricación terminada unas 3 semanas antes de lo previsto, hay holgura entre el fin de fabricación y el despacho planificado (23-11 al 14-12-26). Adelantar el despacho ganaría semanas sobre la nacionalización, que es el tramo de mayor riesgo de esta provisión (PA-01) y el que condiciona la adecuación de HARG (PA-02 y PA-05)."),
]
SALAS_TXT=[
 ("Identificación","Informe de avance ABB Nº 7 (R-2631036 - Informe de Avance nro 7_A), revisión A del 10-12-2026, realizado por R. Mack y aprobado por M. Puga. Período informado: noviembre 2026. Alcance: órdenes de compra 45089944971 (SE#3) y 45089944973 (SE#4)."),
 ("Hito del período","LOS EQUIPOS EMPEZARON A SALIR DE FÁBRICA CON FAT APROBADA. Tablero 102-CCM-005: fabricado con FAT aprobada. Tableros 102-TGMT-001 y 102-TGMT-002: fabricados con FAT aprobada. Tablero 102-CCM-006: fabricado y en ensayos internos, FAT programada. Tablero 102-CCM-007: en proceso final de fabricación, FAT programada. Sistema UPS y baterías: fabricado, con la FAT realizada pero con observaciones abiertas (ver PA-22). Es el primer informe del paquete con ensayos de aceptación efectivamente aprobados."),
 ("Las dos salas, en cambio","La SALA 4 está «en proceso de fabricación» (fabricación 40% en noviembre, 65% previsto en diciembre) y la SALA 3 en «etapa temprana de fabricación: corte de perfiles estructurales» (fabricación 0%, 10% previsto en diciembre). Son los dos paquetes de menor avance del alcance: 52% y 43% respectivamente, contra 84% a 95% de los equipos que van adentro."),
 ("Lo que sigue sin aprobarse","Tercer mes consecutivo: la ingeniería de las SALAS, básica y de detalle, sigue con APROBACIÓN PARCIAL. ABB repite textualmente que «se observan nuevos comentarios en las sucesivas revisiones que impiden la aprobación final y emisión de ingeniería para fabricación», lo incluye entre los factores potenciales de retraso y lo eleva a los temas pendientes prioritarios como «acción requerida por parte de AESA para el mes de diciembre». La diferencia con el informe anterior es que la fabricación ya arrancó igual. Ver PA-08."),
 ("Fechas contractuales vs objetivo","ABB RATIFICA por tercer informe consecutivo la versión optimista: SALA 3 contractual 14-05-2027 contra objetivo 23-04-2027 (mejora de 21 días); SALA 4 contractual 08-04-2027 contra objetivo 25-03-2027 (mejora de 14 días). Sostener esas fechas con la sala 3 recién en corte de perfiles y la ingeniería del shelter sin aprobar es el compromiso más exigente del paquete."),
 ("Ductos de barras","Avance real: diseño 3D avanzado, con definición de tramos, soportes y piezas de acople para el diseño final, e INGENIERÍA BÁSICA EMITIDA PARA APROBACIÓN. La especialidad Ingeniería pasó del 50% al 80% y se prevé 100% en diciembre; fabricación y transporte siguen en 0%. ABB espera de AESA, dentro de diciembre, la aprobación de esa ingeniería y la confirmación del diseño de la conexión con los transformadores de Miron y de la soportería en el exterior de la sala. Reitera por tercer mes el pedido de adecuar la fecha contractual de las posiciones 120, 130 y 140 de la OC 45089944971. Ver PA-07."),
 ("Situación contractual","Pólizas de fiel cumplimiento y fondo de reparo de ambas OC emitidas por ABB y APROBADAS POR AESA. Se presentaron y acordaron las aclaraciones solicitadas por AESA sobre los hitos de certificación de ambas órdenes, y los documentos de compra fueron revisados en consecuencia. La nota de cambio Nº 1 (R-2631036-NC1_A) está aprobada y su nota de pedido fue recibida en agosto."),
 ("Calidad — documentación aprobada","Treinta documentos con calificación APR: procedimientos de END, de soldadura (WPS/WPQ/PQR) y de pintura; protocolos FAT de las salas 3 y 4; PIE de la sala 3; PIE y procedimiento de FAT de los tableros CCM, con los protocolos de 005, 006 y 007; PIE y procedimiento de FAT de los TGMT, con los protocolos de 001 y 002; PIE y procedimiento de FAT del sistema de corriente continua y del sistema UPS, con sus protocolos; PIE y procedimiento de FAT de los tableros auxiliares, con los protocolos de los cinco tableros. Quedan en ACO (aceptado con comentarios) los welding maps de las estructuras de ambos shelters y el PIE de la sala eléctrica 4."),
 ("Órdenes a subproveedores","Sin cambios en las ocho órdenes. Cumplidas: variadores de BT (FIABB Finlandia) y de MT (CNABB China) el 06-11-26, ambos hoy en tránsito marítimo al 80%. Tableros de MT (BRABB Brasil) y sistema UPS (KMT Argentina) el 27-11-26, ambos fabricados. Pendientes: tableros CCM (BRABB Brasil) 25-01-27 · tableros auxiliares (Mehcco Argentina) 28-01-27 · salas 3 y 4 (Bottino Argentina) 14-05-27 y 08-04-27 · DUCTOS DE BARRAS con EAE Turquía: «tbd», tercer mes sin fecha comprometida."),
 ("Previsión de FAT y resultados","Sistema UPS y baterías 18 al 20-11-26 en Santa Fe: APROBADA CON COMENTARIOS, observaciones en proceso de resolución. Tableros TGMT 30-11 al 04-12-26 en Sorocaba: APROBADA. Tableros CCM 30-11 al 12-12-26 en Sorocaba: 102-CCM-005 APROBADA, los otros dos programados. Tableros auxiliares 15 al 16-12-26 en AMBA (la Rev13 los ubicaba 14-16/12). Sala eléctrica #4 22 al 26-02-27 y sala eléctrica #3 29-03 al 02-04-27, ambas en Mendoza."),
 ("Certificación de diciembre","OC 45089944971, total USD 1.380.029,55: hitos 1 y 2 por USD 598.791,36 (envío y aprobación de ingeniería básica de los CCM) facturados en diciembre · hito 1 de ductos por USD 49.067,08 (envío de ingeniería básica, posiciones 120 y 130) facturado en diciembre · hitos 2 y 3 por USD 72.752,44 con proforma solicitada · hito 4 por USD 60.627,03 (25% de acopio en depósito ABB) SUPEDITADO A INSPECCIÓN DE CAJONES EN DEPÓSITO ABB · hito 3 por USD 221.095,19 (FAT del CCM-005) con proforma solicitada · hito 3 por USD 377.696,44 (FAT de CCM 6 y 7) dependiente del desarrollo de la FAT, de la liberación por AESA/Pluspetrol y de los tiempos de gestión de la póliza de caución. OC 45089944973, total USD 377.156,58: hitos 2 y 3 por USD 119.085,77 con proforma solicitada y hito 3 por USD 258.070,81 (FAT de los TGMT) con proforma enviada para aprobación de AESA. Ver PA-24."),
 ("Facturación acumulada","OC 45089944971: ocho certificaciones por USD 2.778.216,02. Las cuatro primeras están PAGADAS; la nº 5 (USD 1.191.654,46, vto. 28-11-26), la nº 6 (USD 109.327,51, vto. 25-12-26) y las nº 7 y 8 (USD 724.537,88 y USD 59.371,17, vto. 09-01-27) figuran «a confirmar». OC 45089944973: seis certificaciones por USD 1.004.931,09, con las tres primeras pagadas y las nº 4, 5 y 6 a confirmar. En dos meses la exposición económica del paquete de salas pasó de USD 2,87 M a USD 3,78 M."),
 ("Eventos previstos para diciembre","Fabricación: finalización de los tableros CCM y de los auxiliares, avance en las salas 3 y 4. Calidad: inspección al proveedor de salas eléctricas para verificar el avance de fabricación; FAT de los tableros auxiliares, del sistema UPS y de los CCM (inicio y finalización) e inicio de la FAT de los tableros de media tensión."),
 ("Temas pendientes prioritarios","Tres, todos de AESA: (1) control de acceso — suministro de los equipos físicos según el cronograma de cada sala (PA-13); (2) APROBACIÓN DE LA INGENIERÍA BÁSICA DE LOS DUCTOS DE BARRAS, requerida para diciembre (PA-07); (3) APROBACIÓN DE LA INGENIERÍA CONSTRUCTIVA DE LAS SALAS, requerida para diciembre (PA-08). La definición de las conexiones del ducto con los transformadores de MT, que figuraba en el informe anterior, se absorbió en el punto (2)."),
]
AVANCE_PMS=[  # (especialidad, peso, oct-26 real, nov-26 previsto, nov-26 REAL, dic-26 previsto, dic-26 pronóstico)
 ("Ingeniería",            "20%","95%","95%","95%","95%","95%"),
 ("Colocación de subórdenes","5%","100%","100%","100%","100%","100%"),
 ("Recepción de materiales","30%","100%","100%","100%","100%","100%"),
 ("Fabricación",           "20%","0%","25%","25%","50%","75%"),
 ("Configuración",         "10%","0%","0%","25%","50%","75%"),
 ("Tests / Inspección",    "10%","0%","0%","0%","25%","25%"),
 ("Despacho",               "5%","0%","0%","0%","0%","0%"),
 ("TOTAL GLOBAL",         "100%","54%","59%","62%","72%","79%"),
]
# avance declarado por cada proveedor en su propio cronograma
AVANCE_PROV=[
 ("ABB — Sala Eléctrica SE#3 (BT)","Informe de avance Nº7 · 10-12-2026","43%","Shelter. Recepción de materiales 60%, fabricación 0% (etapa temprana: corte de perfiles). Previsto dic-26: 49%. SIGUE SIENDO EL PAQUETE DE MENOR AVANCE DE LA PROVISIÓN; en la Rev13 figuraba en 34%. Los equipos que van adentro están entre el 84% y el 98%."),
 ("ABB — Sala Eléctrica SE#4 (MT)","Informe de avance Nº7 · 10-12-2026","52%","Shelter. Recepción de materiales 50%, fabricación 40%. Previsto dic-26: 63%. Avanzó 3 puntos en el mes contra los 6 que el informe anterior pronosticaba (55%)."),
 ("ABB — Ductos de barras","Informe de avance Nº7 · 10-12-2026","24%","Ingeniería 80% (100% prevista en diciembre), con la básica EMITIDA PARA APROBACIÓN de AESA; fabricación y transporte marítimo en 0%. Previsto dic-26: 30%. Plazo de entrega SIN CONFIRMAR — ver PA-07."),
 ("ABB — PMS (Power Management System)","Informe de avance Nº6 · 30-11-2026","62%","Avance físico ponderado, 3 puntos POR ENCIMA del previsto (59%). Fabricación 25% y Configuración 25%, las dos arrancaron. Reparo: la única actividad física declarada es la platina de la maqueta del 16-12 — ver PA-18."),
 ("CAT Miron — Transformadores","Acta de inspección Nº1 · 21-10-2026 + pedido de FAT parcial del 02-12-2026","parcial","Sin informe de avance desde octubre. El 02-12-2026 el proveedor solicitó una FAT PARCIAL, lo que confirma que la provisión se libera por lotes. Las cuatro entregas comprometidas (13-11, 27-11, 04-12 y 11-12) no tienen acta de recepción incorporada al expediente — ver PA-23."),
 ("Inauco — PCS / SCADA / Comunicaciones","Informe de avance Nº1 · 21-12-2026","ing. 95%","PRIMER INFORME DE TODA LA GESTIÓN. Ingeniería 95% (36 de 38 documentos en Rev.0 y aprobados) · configuración de SCADA 64% y de PLC 45% · hardware crítico recibido e inspeccionado el 27-11 · repuestos entregados el 04-12 · certificación: materiales 74%, servicios 18%. Entrega del 04-05-2027 EN PLAZO, cero días de desvío."),
 ("HPH — HIMA Paul Hildebrandt (Alemania)","Supplier Progress Report Nº01 · 15-10-2026","fabricación 100%","DOS MESES Y MEDIO SIN INFORME. La única noticia del período es de terceros: AESA informó en la KOM de HIMA del 16-12 que los tres gabinetes estaban previstos para despacho hacia INAUCO esa semana, y se fijó la apertura conjunta para la semana del 18-01-2027. Sigue sin constar el acta de la inspección de fábrica, la documentación de embarque y la carta de crédito vencida el 30-10 — ver PA-14, PA-15 y PA-01."),
 ("HARG — HIMA Argentina","Minutas KOM 15, 16 y 21-12-2026","en lanzamiento","OC 4900123904 aceptada el 25-11-2026. KOM administrativa (15-12), KOM técnica (16-12) y reunión técnica 2 (21-12) realizadas. El cronograma detallado del proveedor está comprometido para fines de diciembre o la primera semana de enero: hasta entonces las fechas siguen siendo un cálculo de AESA con 72 días de corrimiento. Segunda OC en negociación y parte del alcance en HOLD."),
]
# avance real por hito al 30-11-2026 (informes ABB Nº6 PMS y Nº7 Salas)
HPHK="HPH — HIMA Paul Hildebrandt (Alemania) · tableros de marshalling"
INAK="Inauco — PCS / SCADA / Comunicaciones"
CMK="CAT Miron — Transformadores (13 unidades)"
SE3K="ABB — Sala Eléctrica SE#3 (BT)"; SE4K="ABB — Sala Eléctrica SE#4 (MT)"; DUCK="ABB — Ductos de barras"
AVANCE_REAL={
 # --- CAT Miron: acta de inspección IN-FC-CAT-19082-261021 (21-10-2026) ---
 (CMK,"Ingeniería — cálculo y diseño (5 órdenes de trabajo)"):("100%","Cumplido en las 5 OT"),
 (CMK,"Ingeniería — proyecto de ingeniería en detalle"):("95%","OT 5211 al 75%"),
 (CMK,"ACOPIO — Conductores BT/MT (foils de aluminio)"):("90%","Verificado en planta con certificados"),
 (CMK,"ACOPIO — Materiales gruesos (gabinetes y resina bicomponente)"):("50%","Resina aprobada en origen"),
 (CMK,"Emisión del Plan de Inspección y Ensayos (PIE) Rev.A"):("100%","Emitido 01-09-26"),
 (CMK,"Fabricación de núcleos — TERCERIZADA (Villa Martelli)"):("—","Ventana de inspección vencida el 06-11-26"),
 (CMK,"Fabricación — bobinado BT/MT"):("0%","Bobinas de distribución en stock"),
 (CMK,"INSPECCIÓN Nº 1 EN PLANTA CAT"):("100%","Sin no conformidades"),
 (CMK,"FAT PARCIAL SOLICITADA POR EL PROVEEDOR"):("—","Solicitada el 02-12-26 — alcance sin definir"),
 (CMK,"ENSAYOS CON PUNTO DE RETENCIÓN — RESTO DEL ALCANCE"):("0%","Sin convocar — PA-23"),
 (CMK,"CONFIRMACIÓN DE RECEPCIÓN DE LOS 4 LOTES"):("—","Sin acta de recepción en el expediente"),
 # --- Inauco: cronograma PG-001 Rev 0 (23-10-2026), avance global 6% ---
 (INAK,"Inicio del proyecto — Recepción de OC de MO + MATERIALES (AESA)"):("100%","Cumplido"),
 (INAK,"Recepción de OC de SEGUROS (AESA)"):("—","No figura entre los pendientes del informe Nº1"),
 (INAK,"Recepción de OC de MANO DE OBRA DE CAMPO (AESA)"):("0%","PENDIENTE — límite 18-05-27 — PA-16"),
 (INAK,"REQ 1 — Recepción de ingeniería de AESA (5 entregas escalonadas)"):("parcial","4 insumos pendientes al 21-12-26 — PA-16"),
 (INAK,"Emisión de ingeniería Rev.A — documentos de tableros"):("100%","83 revisiones de 38 documentos"),
 (INAK,"Emisión de procedimientos de FAT y SAT de tableros (Rev.0)"):("100%","06-11-26, una semana antes de lo previsto"),
 (INAK,"Emisión de ingeniería Rev.0 — INGENIERÍA PARA CONSTRUCCIÓN (7A, 7B y COM-07)"):("95%","36 de 38 documentos en Rev.0 — emitida en fecha"),
 (INAK,"REQ 3 — FREEZING POINT: aprobación de ingeniería para construcción"):("100%","CUMPLIDO — AOM entre el 9 y el 11-12-26"),
 (INAK,"ACOPIO — REQ 6: Recepción de HW (materiales críticos)"):("100%","Inspeccionado por AESA el 27-11-26, satisfactorio"),
 (INAK,"Entrega de repuestos mínimos recomendados (SC-7) en Base Operativa Centenario"):("100%","Entregados el 04-12-26, certificados al 100%"),
 (INAK,"INICIO DE CONSTRUCCIÓN DE TABLEROS"):("100%","Ingeniería y materiales verificados en los 3 tableros"),
 (INAK,"Pruebas de integración con ABB (PMS) en Buenos Aires"):("0%","NO SE HIZO — reprogramada por AESA — PA-03"),
 (INAK,"FREEZING POINT DE CONFIGURACIÓN (16 semanas antes de la iFAT)"):("0%","VENCIDO el 07-12-26 — PA-16"),
 (INAK,"Fin de configuración de PLC, comunicaciones y SCADA"):("SCADA 64% · PLC 45%","Pantallas de seguridad pendientes"),
 # --- HPH: Supplier Progress Report Nº01 (15-10-2026) ---
 (HPHK,"Ingeniería de detalle / especificación"):("80%","En curso — sin documentos vencidos"),
 (HPHK,"ACOPIO / disposición de materiales"):("100%","Material de la orden principal ENTREGADO"),
 (HPHK,"FABRICACIÓN DE LOS TABLEROS DE MARSHALLING"):("100%","COMPLETADA — los 3 tableros"),
 (HPHK,"Emisión de documentación de ingeniería (diagramas de conexionado)"):("—","A CONFIRMAR — previsto 21-10-26"),
 (HPHK,"Emisión de documentación de ingeniería (cálculos térmicos y procedimientos FAT/SAT)"):("0%","Previsto 30-10-26"),
 (HPHK,"LETTER OF CREDIT de la orden ampliada (AESA)"):("0%","PENDIENTE — vence 30-10-26"),
 (HPHK,"Inspección / HW check de los 3 tableros"):("0%","Semana 44 o 45 — remote HW check a definir"),
 (HPHK,"Entrega DAP Ezeiza AEROPUERTO (Argentina)"):("—","15-12-26 — sin confirmación del proveedor"),
 (HPHK,"Despacho de los 3 gabinetes hacia INAUCO (informado por AESA en la KOM del 16-12)"):("—","Informado por AESA, no por HPH — PA-15"),
 (HPHK,"APERTURA, INSPECCIÓN Y DESCONSOLIDACIÓN CONJUNTA (AESA / HIMA / PPSA / Inauco)"):("0%","Tentativa: semana del 18-01-27 — PA-01"),
 # --- ABB Salas: informe Nº7 (10-12-2026) ---
 (SE3K,"Emisión de ingeniería básica"):("100%","Cumplido"),
 (SE3K,"Aprobación de ingeniería básica"):("parcial","APROBACIÓN PARCIAL — comentarios abiertos"),
 (SE3K,"FREEZING POINT — ingeniería básica"):("0%","VENCIDO hace 6 semanas"),
 (SE3K,"Emisión de ingeniería de detalle"):("95%","En curso"),
 (SE3K,"Aprobación de ingeniería de detalle — EQUIPOS"):("100%","APROBADA para fabricación — hito del período"),
 (SE3K,"Aprobación de ingeniería de detalle — SALA"):("parcial","VENCIDA el 13-10-26 — aprobación parcial"),
 (SE3K,"ACOPIO — Materiales de los CCM (críticos y secundarios)"):("100%","CUMPLIDO al cierre de noviembre"),
 (SE3K,"ACOPIO — Rectificadores / UPS / baterías"):("100%","CUMPLIDO · FAT con observaciones — PA-22"),
 (SE3K,"ACOPIO — Tableros auxiliares"):("100%","COMPLETO — certificación hito 4 en nov"),
 (SE3K,"Inicio de fabricación en fábrica de origen"):("100%","CCM-005 y 006 FABRICADOS · 007 en proceso final"),
 (SE3K,"FAT EN FÁBRICA DE ORIGEN — equipos"):("parcial","UPS con observaciones · CCM-005 APROBADA"),
 (SE3K,"Fabricación del shelter (base, estructura, revestimiento, pintura, inst. eléctrica)"):("0%","INICIADA: corte de perfiles. Shelter al 43%, el más bajo"),
 (SE4K,"Emisión de ingeniería básica"):("100%","Cumplido"),
 (SE4K,"Aprobación de ingeniería básica"):("parcial","APROBACIÓN PARCIAL — comentarios abiertos"),
 (SE4K,"FREEZING POINT — ingeniería básica"):("0%","VENCIDO hace 6 semanas"),
 (SE4K,"Emisión de ingeniería de detalle"):("95%","En curso"),
 (SE4K,"Aprobación de ingeniería de detalle — EQUIPOS"):("100%","APROBADA para fabricación — hito del período"),
 (SE4K,"Aprobación de ingeniería de detalle — SALA"):("parcial","VENCIDA el 13-10-26 — aprobación parcial"),
 (SE4K,"ACOPIO — Celdas MT (materiales principales y secundarios)"):("100%","CUMPLIDO — los dos TGMT fabricados"),
 (SE4K,"ACOPIO — Variadores MT (China) y BT (Finlandia)"):("100%","Fabricación y ensayos finalizados"),
 (SE4K,"ACOPIO — Tableros auxiliares"):("100%","COMPLETO — certificación hito 4 en nov"),
 (SE4K,"Inicio de fabricación en fábrica de origen"):("100%","TGMT-001 y 002 FABRICADOS con FAT aprobada"),
 (SE4K,"FAT EN FÁBRICA DE ORIGEN — equipos"):("parcial","TGMT APROBADA · auxiliares 15-16/12"),
 (SE4K,"Fabricación del shelter (base, estructura, revestimiento, pintura, inst. eléctrica)"):("40%","EN PROCESO — 65% previsto en diciembre"),
 (DUCK,"Emisión layout instalación + detalle conexionado trafo"):("100%","Cumplido"),
 (DUCK,"Diseño de ductos de barras"):("80%","Diseño 3D avanzado · básica emitida para aprobación"),
 (DUCK,"Aprobación de diseño"):("0%","ACCIÓN DE AESA requerida en diciembre — PA-07"),
 # --- ABB PMS: informe Nº6 (30-11-2026) ---
 (PMSK,"Inicio de contrato — Recepción / aceptación OC"):("100%","Cumplido"),
 (PMSK,"Kick-off Meeting (KOM) y planificación detallada"):("100%","Cumplido"),
 (PMSK,"Emisión de ingeniería básica (documentación para aprobación)"):("100%","Cumplido · certificado"),
 (PMSK,"Aprobación de ingeniería básica (AESA)"):("100%","Cumplido · certificado"),
 (PMSK,"Emisión de ingeniería Rev.0"):("100%","Cumplido"),
 (PMSK,"Aprobación ingeniería Rev.0 — FREEZING POINT"):("100%","Cumplido"),
 (PMSK,"ACOPIO — Inicio de compra de materiales"):("100%","Cumplido"),
 (PMSK,"ACOPIO — Material S800 y tableros"):("100%","Verificado en stock el 22-10-26"),
 (PMSK,"ACOPIO — Switches de red"):("100%","Verificado en stock el 22-10-26"),
 (PMSK,"Configuración / programación del sistema"):("25%","Arrancó ADELANTADA (previsto 0%) — PA-11"),
 (PMSK,"INSPECCIÓN DE ACOPIO EN STOCK ABB/DHL (witness AESA)"):("100%","100% de los materiales verificados"),
 (PMSK,"ACOPIO DE MATERIALES COMPLETO"):("100%","Cumplido y certificado en oct-26"),
 (PMSK,"INICIO DE ARMADO DE TABLEROS"):("25%","Sólo la platina de la maqueta — PA-18"),
 (PMSK,"Pruebas de Maqueta Integrada PMS/CCM/PCS — CPF1"):("—","Sin registro de ejecución en los informes Nº5 ni Nº6"),
 (PMSK,"Emisión de procedimientos de FAT y SAT (Rev.A)"):("0%","2.ª postergación: ahora a diciembre — PA-21"),
 (PMSK,"Configuración de variables de comunicación y lógicas del sistema"):("25%","EN CURSO — sin los mapas de AESA — PA-11"),
 (PMSK,"Pruebas de Maqueta Integrada PMS/CCM/PCS — CPF2 (integración con PCS Inauco)"):("0%","REPROGRAMADA al 16-17/12/26"),
}
AVANCE_TXT=[
 ("Identificación (ABB PMS)","Informe de avance ABB Nº 6 (E-2611027 — Informe de Avance CPF2 LA CALERA, NOV 2026), revisión A del 30-11-2026, realizado por Pablo Kalis y aprobado por V. Toledo, firmado digitalmente el 01-12-2026. Período informado: noviembre 2026. Orden de compra 4508945953."),
 ("Avance del período (ABB PMS)","Avance físico real de noviembre 62% contra 59% previsto: TRES PUNTOS POR ENCIMA DEL PLAN. La especialidad Fabricación arrancó y llegó al 25% previsto, y la Configuración llegó al 25% cuando el plan la ubicaba en 0%. Ingeniería 95%, colocación de subórdenes 100%, recepción de materiales 100%. Tests/Inspección y Despacho siguen en 0%. Pronóstico de diciembre: 79% (previsto 72%)."),
 ("El reparo sobre la fabricación","El número dice 25% pero el texto del informe dice otra cosa: la única actividad declarada en el área de Fabricación es «Inicio de Fabricación en las instalaciones del fabricante (Platina a utilizarse en la maqueta el 16 de diciembre)». Los tableros de SE#3 y SE#4 aparecen recién en los eventos del próximo mes, como «continuar con el armado y fabricación». Es decir: lo que arrancó es la platina de la maqueta, no el armado de los tableros. Con el fin de armado comprometido para el 17-12-2026 y un pronóstico propio del 75% para fin de diciembre, la fecha no se sostiene. Ver PA-18."),
 ("La prueba de integración se movió al 16 de diciembre","ABB y AESA mantienen el acuerdo de hacer pruebas anticipadas con la maqueta de CPF1 y los materiales y cubicles de UMC propios de CPF2, en conjunto ABB / AESA / PLUSPETROL, con participación de INAUCO por la comunicación con el PCS. La fecha pasa de la semana del 30 de noviembre al 16 DE DICIEMBRE DE 2026, con una duración aproximada de 2 días. Con el cambio desaparece la colisión de witness del 30-11 que señalaba la Rev13: PA-19 se cierra. ABB está fabricando la platina específicamente para esta prueba."),
 ("Procedimientos de FAT y SAT: segunda postergación","El informe vuelve a ubicar, entre los eventos del próximo mes, el desarrollo del protocolo de aceptación en fábrica (FAT) y su registro de pruebas, y del protocolo de aceptación en sitio (SAT) y su registro. Es exactamente el mismo texto del informe Nº5: dos meses consecutivos postergados sobre una emisión que la Rev12 preveía para octubre. Con la FAT prevista del 25 al 29-01-2027, el protocolo llegaría después del ensayo. Ver PA-21."),
 ("Ingeniería y calidad del período","El informe no registra documentos nuevos emitidos en noviembre —la lista de ingeniería es la misma del informe Nº5— y declara «sin actividades en el periodo» en el área de Calidad/Inspección. La ingeniería se mantiene en 95% desde octubre."),
 ("Situación contractual y certificación","«Durante el presente período no se registraron avances en la certificación, ni cambios contractuales», lo que coincide con el plan acordado: el hito C-3 de noviembre no tiene monto asignado. Siguen vigentes la certificación nº 1 del 27-08-2026 por USD 176.044,58 y la nº 2 del 27-10-2026 por USD 220.055,72, con USD 396.100,29 acumulados sobre un total de USD 907.315,10. Los hitos que vienen: contra finalización de la FAT USD 176.044,57 (feb-27) · contra entrega de equipos USD 264.066,86 más DataBook USD 44.011,14 (mar-27) · contra entrega de repuestos USD 27.092,24 (may-27)."),
 ("Temas pendientes prioritarios (insumos de AESA)","Se repiten por TERCER MES CONSECUTIVO, palabra por palabra desde el informe Nº4: (1) definiciones de señales cableadas en cada equipo, con indicación de las borneras de vinculación al PMS (transformadores, generadores, seccionador bajo carga); (2) mapa Modbus y definición de señales de los equipos a integrar (UPS, generadores, multimedidores); (3) mapas Profinet y definición de señales de UMC y VFD. La configuración arrancó igual, al 25%, pero lo que avanza sin estos mapas es la base del sistema, no el mapeo de señales. Ver PA-11."),
 ("FAT integral del shelter","Se mantiene el acuerdo entre ABB y AESA de realizar la FAT integral de las salas en planta shelterista, en un período de 5 días y verificando una muestra representativa de señales. El protocolo «será definido por ABB y emitido en los próximos meses»: es el mismo texto del informe anterior, sin fecha comprometida. Ver PA-12."),
 ("Alcance de los tableros","Tablero PMS de control de la SALA 3: tres cuerpos de 2200×800×600 mm. Tablero PMS de control de la SALA 4: un cuerpo de 2200×800×600 mm. Ambos alojan controladores redundantes, módulos de E/S, placas de comunicaciones IEC 61850, Profinet y Modbus, y switches IEC 61850, Profinet y Modbus TCP. Los tableros se construyen en MEHCCO S.A., Pasaje Ricardo Güiraldes 4567 (1650), San Martín, Buenos Aires."),
 ("Fuera del alcance","Módulo adicional de entradas (oferta OPP-26-8808080 Rev.0, típico DOL_TIPICO-01A): el informe repite que AESA aceptó el 23-07-26 avanzar con la gestión interna de ABB para no impactar las pruebas de integración de nov/dic, y que la gestión y la ejecución de esa PO no forman parte del presente alcance. La prueba es el 16-12: verificar antes que el módulo esté disponible. Ver PA-20."),
 ("Vigencia de estos datos","Se incorporan los dos informes de ABB del período: PMS Nº6 (30-11-2026, noviembre) y Salas Eléctricas Nº7 (10-12-2026, noviembre). Ninguno de los dos reemite cronograma: las fechas base siguen siendo las del REV 0 «Para construcción» del 14-10-26 y del SEP-2026 REV 0 del 01-10-26, con los ajustes que los propios informes declaran. Se incorpora además, por información de AESA, la colocación de la OC de HIMA Argentina el 20-11-2026 con aceptación del proveedor el 25-11-2026, y el pedido de FAT parcial de CAT Miron del 02-12-2026. No se recibieron informes nuevos de HPH, Inauco ni HARG."),
 ("Provisiones sin informe de avance","Presentan informe mensual de avance ABB —por separado para Salas Eléctricas (Nº 7) y para el PMS (Nº 6)— y HPH / HIMA Alemania (Nº 1, de octubre, sin continuidad desde entonces: van dos meses). Faltan INAUCO, CAT MIRON y HARG. Ahora que HARG tiene contrato en vigor desde el 25-11, corresponde incorporarla al régimen de informe mensual con el mismo formato ponderado que usa ABB."),
]
# ---------------- Comparativo entre provisiones (Rev11) ----------------
# (provisión, última revisión del cronograma, estado del documento, entrega, cambio vs. rev. anterior,
#  avance declarado, informe de avance, insumo de AESA pendiente)
COMPARATIVO=[
 ("ABB — Sala Eléctrica SE#3 (BT)","REV 0 · 14-10-26","Para construcción","23/04/2027","Sin informe nuevo en el período · la fabricación del shelter sigue en etapa temprana","43% shelter · equipos 84-98%","Nº 7 · 10-12-26","APROBAR LA INGENIERÍA CONSTRUCTIVA · control de acceso 13-02-27"),
 ("ABB — Sala Eléctrica SE#4 (MT)","REV 0 · 14-10-26","Para construcción","25/03/2027","Sin informe nuevo en el período · TGMT fabricados con FAT aprobada","52% shelter · equipos 87-100%","Nº 7 · 10-12-26","APROBAR LA INGENIERÍA CONSTRUCTIVA · control de acceso 04-01-27, en una semana"),
 ("ABB — Ductos de barras","REV 0 · 14-10-26","Para construcción","08/07/2027","Sin informe nuevo · la ingeniería básica sigue esperando aprobación de AESA","24% (30% previsto a dic-26)","Nº 7 · 10-12-26","Aprobar la ing. básica y definir conexión a trafos y soportería · responder la adecuación contractual"),
 ("CAT Miron — Transformadores","Act. 29-09-26","Para información","11/12/2026","Sin novedades desde el pedido de FAT parcial del 02-12 · entregas sin acta","Ingeniería 100% · fabricación en curso","Acta de insp. Nº1 · 21-10-26","Definir alcance de la FAT parcial y convocar el resto de los puntos de retención"),
 ("ABB — PMS","SEP-2026 REV 0 · 01-10-26","Emitido","17/02/2027","LA PRUEBA DE INTEGRACIÓN DEL 16-12 NO SE HIZO: reprogramada a ene-feb 2027","62% (vs 59% previsto)","Nº 6 · 30-11-26","Tabla Modbus del PMS antes del 31-12-26 · señales cableadas y mapas Profinet (PA-11)"),
 ("Inauco — PCS / SCADA / Comunicaciones","REV 0 · 23-10-26","Para construcción","04/05/2027","PRIMER INFORME DE AVANCE · entrega ratificada sin desvío · ingeniería para construcción aprobada","Ing. 95% · SCADA 64% · PLC 45%","Nº 1 · 21-12-26","4 insumos de ingeniería vencidos (freezing point 07-12) · 3 adicionales sin OC · OC de MO de campo"),
 ("HPH — HIMA Paul Hildebrandt (Alemania)","Schedule 16-08-26","Vigente","25/01/2027","Dos meses y medio sin informe · despacho hacia INAUCO informado por AESA, no por el proveedor","Fabricación 100% · ingeniería 80%","Nº 1 · 15-10-26","Letter of Credit de la orden ampliada — VENCIDA el 30-10-26 · cerrar el destino de los gabinetes"),
 ("HARG — HIMA Argentina","PSCH_CPF2_Rev3 · 04-09-26","A REEMITIR — comprometido para la 1.ª semana de enero","02/06/2027","PROYECTO LANZADO: KOM 15 y 16-12 y reunión técnica 2 el 21-12 · aparece el frente del paro de febrero","En lanzamiento","Minutas KOM · 15/16/21-12-26","Segunda OC en negociación · 6 de 10 documentos de ingeniería en elaboración · alcance del paro sin cerrar"),
]
COMPARATIVO_OBS=[
 ("Qué cambió en esta revisión","Dos provisiones que estaban en silencio volvieron a hablar, y las dos son del camino crítico. INAUCO presentó el primer informe de avance de toda la gestión, con cinco meses de datos reales que reemplazan el 6% estimado. HIMA ARGENTINA lanzó el proyecto con tres reuniones en una semana. Ninguna de las dos mueve la fecha de cierre —el camino crítico sigue cerrando el 02-06-2027—, pero juntas cambian el diagnóstico: el problema ya no es cuándo cierra el paquete sino que hay una fecha intermedia, el 16-02-2027, que no se va a cumplir."),
 ("Lo que trae el informe de Inauco","Es el mejor informe del paquete en calidad de datos. Ingeniería al 95%, con 36 de 38 documentos en Rev.0 y aprobados; la ingeniería para construcción de los tres tableros emitida en fecha el 20-11 y aprobada por AESA entre el 9 y el 11-12; hardware crítico recibido en plazo e inspeccionado por AESA el 27-11 con resultado satisfactorio; repuestos entregados el 04-12; SCADA al 64% con 27 pantallas sobre el 90%; PLC al 45%. Y la entrega del 04-05-2027 ratificada con cero días de desvío en los cinco equipos."),
 ("La restricción que cambió de lugar","El mismo informe trae el dato que reordena el cronograma: «los tableros de HIMA son necesarios para la FAT y deben estar finalizados para el inicio de la Pre-iFAT (16/02/2027)». Con el corrimiento de 72 días, la adecuación de HARG termina el 11-04-2027: 54 días tarde. Y aun arrancándola el 18-01, apenas recibidos los gabinetes, las seis semanas cierran el 01-03: dos semanas tarde. Hasta ahora PA-05 era una oportunidad de recuperar margen; ahora es un desfase determinado que hay que administrar. Ver PA-05."),
 ("HARG dejó de ser una incógnita contractual","El proyecto se lanzó: KOM administrativa el 15-12, KOM técnica el 16-12 con Pluspetrol presente y una segunda reunión técnica el 21-12 que revisó ocho gabinetes uno por uno. El alcance de la OC 4900123904 está escrito. HIMA se comprometió a presentar el cronograma detallado a fines de diciembre o, como máximo, la primera semana de enero: ése es el documento que debe reemplazar nuestro cálculo de 72 días. Hasta que llegue, HARG es la única provisión del paquete cuyas fechas son una cuenta de AESA."),
 ("Pero el alcance está partido en dos","Hay una segunda orden de compra en negociación y puntos del alcance en condición de HOLD. HIMA pidió postergar las KOM hasta recibirla; AESA decidió avanzar igual. El frente nuevo —diecisiete intervenciones sobre gabinetes existentes, cinco de ellas dentro del paro de planta de febrero— cae con alta probabilidad en la parte no contratada, y HIMA ya dijo que no estaba completamente identificado en el alcance inicial y que completarlo antes de febrero podría resultar difícil. Ver PA-26 y PA-27."),
 ("La prueba de integración no se hizo","El informe Nº6 de ABB declaraba estar fabricando una platina para la prueba del 16-12. El informe Nº1 de Inauco, cerrado al 18-12, registra que las pruebas con ABB fueron reprogramadas por AESA a enero o febrero de 2027. Es la tercera fecha caída y la primera por decisión propia. La causa está identificada y es la misma de siempre: la tabla Modbus del PMS, que Inauco pidió por última vez el 10-12 y que ABB reclama desde hace tres meses. PA-03 se reabre."),
 ("El patrón, ahora con nombre","El mismo paquete de definiciones —señales cableadas, mapa Modbus, matrices de causa y efecto, lista de I/O, filosofía de operación, listado de alarmas— lo están esperando tres proveedores a la vez: ABB para configurar el PMS (PA-11), Inauco para cerrar la configuración antes de un freezing point ya vencido (PA-16) y HIMA para empezar la ingeniería del SIS (PA-28). Seis de los diez documentos que AESA debe enviar a HIMA están en elaboración, incluidas las tres matrices causa-efecto y la lista de I/O. Conviene resolverlo una sola vez, para los tres."),
 ("Un alcance que no es de nadie","Las reservas del gabinete 600-SSS-MC-001 de la zona de Generación están pendientes de definición de Pluspetrol desde el 30-01-2026, con cuatro pedidos sin respuesta. AESA dejó constancia de que no compró hardware ni contrató adecuación para ese gabinete. La verificación de Pluspetrol del 14-12 confirma que faltan los bornes de marshalling, que no hay cableado de cruzada entre las FTA y las borneras de campo y que no alcanzan las alimentaciones para los cinco transmisores AT. Es trabajo que alguien tendrá que hacer, idealmente en el paro de febrero. Ver PA-29."),
 ("Convergencia de enero y febrero de 2027","Enero: apertura e inspección conjunta de los gabinetes de HPH (semana del 18), cronograma detallado de HIMA (primera semana), FAT de tableros CCM 6 y 7, y la prueba de integración PCS↔PMS si se consigue fecha. Febrero: cierre de construcción de tableros de Inauco y arranque de la Pre-iFAT el 16, FAT de la sala SE#4 del 22 al 26 en Mendoza, y el paro de planta con cinco intervenciones sobre gabinetes existentes. Es el mes más cargado de todo el proyecto y llega con tres definiciones sin tomar."),
 ("Los dos extremos del paquete","HPH entregó el 15-12-26 en Ezeiza y el ducto de barras llega el 08-07-27, casi siete meses después. Entre ambos hay trece transformadores esperando almacenados sin acta de recepción (PA-10 y PA-23) y un camino crítico de sistemas que cierra el 02-06-27. La diferencia con la revisión anterior es que ahora sabemos dónde se va a romper primero: el 16 de febrero, cuando la Pre-iFAT de Inauco arranque sin los marshalling del SIS."),
]

NOTAS=[
 "Rev15 — cambio 1: INAUCO presentó el PRIMER INFORME DE AVANCE DE TODA LA GESTIÓN (C5155 - 129-008 - Informe 1, 21-12-2026, período 28-07 al 18-12-2026). Reemplaza el 6% estimado por datos reales: ingeniería 95% (36 de 38 documentos en Rev.0 y aprobados por AESA: 23 APR, 12 AOM y 1 ACO), 83 revisiones en 13 envíos, hardware crítico recibido en plazo e inspeccionado por AESA el 27-11-2026 con resultado satisfactorio, repuestos entregados el 04-12-2026, configuración de SCADA 64% y de PLC 45%, certificación de materiales 74% y de servicios 18%. La entrega de los cinco equipos el 04-05-2027 queda RATIFICADA con cero días de desvío.",
 "Rev15 — cambio 2: la INGENIERÍA PARA CONSTRUCCIÓN de los tableros 7A, 7B y COM-07 se emitió en Rev.0 el 20-11-2026, en la fecha prevista, y AESA la aprobó con observaciones menores entre el 9 y el 11-12-2026, devolviéndola el 14-12 con el transmittal VE-TE-TR-0028. El Requisito 3 del cronograma queda CUMPLIDO, con tres semanas de atraso imputables al ciclo de revisión de AESA y sin impacto declarado sobre la entrega.",
 "Rev15 — cambio 3 (EL MÁS IMPORTANTE): el informe Nº1 de Inauco fija una condición que hasta ahora no estaba escrita en ningún documento — «los tableros de HIMA son necesarios para la FAT y deben estar finalizados para el inicio de la Pre-iFAT (16/02/2027)». Con el corrimiento de 72 días, la adecuación de HARG corre del 03-03 al 11-04-2027: termina 54 días después. Aun arrancándola el 18-01-2027, la semana de la apertura conjunta de los gabinetes, las seis semanas cierran el 01-03-2027, dos semanas tarde. Para llegar al 16-02 habría que empezar el 05-01-2027, con los tableros todavía en aduana. PA-05 deja de ser una optimización disponible y pasa a ser un desfase determinado.",
 "Rev15 — cambio 4: las PRUEBAS DE INTEGRACIÓN CON ABB en Buenos Aires NO SE EJECUTARON. Estaban previstas para el 01 y 02-12-2026, ABB las había movido al 16-12 y el informe Nº1 de Inauco, cerrado al 18-12, consigna que fueron reprogramadas POR AESA a enero o febrero de 2027, sin fecha. Es la tercera fecha caída y la primera originada por el EPC. La condición que la bloquea es la tabla Modbus del PMS, que Inauco reclamó el 10-12-2026 y necesita antes del 31-12-2026, y que es el mismo mapa que ABB pide desde hace tres meses. PA-03 se REABRE.",
 "Rev15 — cambio 5: el FREEZING POINT DE CONFIGURACIÓN de Inauco, ubicado por su propia oferta 16 semanas antes de la iFAT —alrededor del 07-12-2026—, está VENCIDO. Siguen pendientes de AESA la filosofía de operación de CPF2 (sin ella no avanza la parte del PCS correspondiente a los equipos de Flowserve), el databook de vendors, la documentación de HIMA (tabla Modbus y configuración, de la que dependen las pantallas de seguridad del SCADA) y el listado de alarmas. Se suman dos definiciones con plazo 31-12-2026: las nuevas señales del listado de I/O IN-LS-001 y la tabla Modbus del PMS. PA-16 reformulado.",
 "Rev15 — cambio 6: tres COTIZACIONES DE ADICIONALES de Inauco siguen sin orden de compra —P00208-SRL del 29-10, P00209-SRL del 30-10 y P00214-SRL del 13-11—, con fecha límite 31-12-2026. El Adicional 2 incorpora cinco barreras de seguridad intrínseca FEMA I3D al tablero 7A más dos de repuesto, que deben comprarse y recibirse antes del montaje de ese tablero. El 7A es justamente el de menor holgura: sus 40 días hábiles de construcción llegan exactos al cierre del 16-02-2027. Nuevo PA-25.",
 "Rev15 — cambio 7: HARG — la orden aceptada el 25-11-2026 es la OC 4900123904, «Servicios asociados al sistema de seguridad». Su alcance es: configuración de la aplicación SIS, documentación, adecuación de los marshalling FGS/ESD-MC-007A, PSS-MC-007A y PSS-MC-007B (incluidas canalizaciones, cableado interno, peinado e identificación de borneras y conductores), modificación de los tableros existentes CPF-PSS-SC-06A y CPF-PSS-MC-06A, FAT de hardware, FAT de software e iFAT, asistencia en SAT y puesta en marcha y documentación final.",
 "Rev15 — cambio 8: HARG — el proyecto se LANZÓ. KOM administrativa el 15-12-2026, KOM técnica y de ingeniería el 16-12-2026 con participación de Pluspetrol, y segunda reunión técnica el 21-12-2026 dedicada a revisar ocho gabinetes uno por uno. HIMA se comprometió a presentar el cronograma detallado —ingeniería, documentación, apertura y adecuación de gabinetes, FAT y liberación— hacia fines de diciembre de 2026 o, como máximo, durante la primera semana de enero de 2027. Ese documento debe reemplazar el corrimiento calculado de 72 días que hoy gobierna la provisión.",
 "Rev15 — cambio 9: HARG — hay una SEGUNDA ORDEN DE COMPRA EN NEGOCIACIÓN. HIMA pidió el 10-12-2026 postergar las KOM hasta recibirla, «de manera de poder realizar el lanzamiento del proyecto con la totalidad del alcance contractual confirmado»; AESA resolvió no retrasarlas y dejar asentados los puntos que quedan en condición de HOLD. Nuevo PA-26.",
 "Rev15 — cambio 10: aparece un FRENTE DE TRABAJO NUEVO — la intervención de los gabinetes existentes, con diecisiete tareas: cinco dentro del PARO DE PLANTA DE FEBRERO DE 2027 (conexionados en CPF-PSS-MC-04A, CPF-ESD-MC-04A y CPF-USS-MC-05A, en los shelters INS004 e INS005) y doce fuera de él. HIMA declaró que esas actividades no estaban completamente identificadas dentro del alcance inicialmente considerado, que necesita el detalle de las intervenciones y que completar todas las modificaciones antes de febrero podría resultar difícil por los tiempos de ingeniería y de materiales. En las diecisiete se repite la misma decisión sin tomar: si se monta bornera frontera de campo —y entonces HIMA provee los bornes y hace el cross wiring— o si el multipar va directo a la bornera spare. Nuevo PA-27.",
 "Rev15 — cambio 11: de los DIEZ DOCUMENTOS DE INGENIERÍA que AESA debe enviar a HIMA, SEIS ESTÁN EN ELABORACIÓN: los diagramas de conexionado de campo PSS y ESD (Rev.0), la lista de I/O (Rev.1), la lista de I/O de Generación (Rev.1) y las tres matrices causa-efecto de CPF, EPF y Generación (Rev.1). Son justamente los documentos que gobiernan la programación del SIS. Nuevo PA-28.",
 "Rev15 — cambio 12: las RESERVAS DEL GABINETE 600-SSS-MC-001 de la zona de Generación están pendientes de definición de Pluspetrol desde el 30-01-2026, con cuatro pedidos sin respuesta (30-01-26, 15-04-26, 01-07-26 y 09-12-26). AESA dejó constancia de que no está comprando hardware para ese gabinete ni contratando servicio de adecuación: sólo los aisladores galvánicos para los detectores de gas y llama. La verificación de Pluspetrol del 14-12-2026 confirma que faltan los bornes de marshalling para los multicables de campo, que no existe cableado de cruzada entre las FTA y las borneras de campo y que no hay alimentaciones suficientes para los cinco transmisores AT. Nuevo PA-29.",
 "Rev15 — cambio 13: HPH — primera señal de movimiento desde el 15-10-2026, aunque no proviene del proveedor. AESA informó en la KOM técnica del 16-12 que los tres gabinetes estaban previstos para despacho hacia INAUCO esa misma semana, y se acordó una apertura, inspección y desconsolidación conjunta de AESA, HIMA, Pluspetrol e INAUCO con fecha tentativa la semana del 18 de enero de 2027. Queda abierto el destino: el 10-12 se había planteado retirarlos de Ezeiza y enviarlos al laboratorio de HIMA Argentina. PA-01 y PA-15 actualizados.",
 "Rev15 — qué NO cambió: el cierre del camino crítico sigue el 02-06-2027 y la última entrega del paquete sigue siendo el ducto de barras el 08-07-2027. No hubo informes nuevos de ABB (Salas ni PMS) ni de CAT Miron en el período, de modo que PA-07, PA-08, PA-11, PA-12, PA-13, PA-17, PA-21, PA-22, PA-23 y PA-24 se arrastran sin novedades. La carta de crédito de HPH (PA-14) lleva ocho semanas vencida.",
 "ALERTA — PA-05: Inauco necesita los tableros de HIMA TERMINADOS el 16-02-2027 y la adecuación de HARG no puede cerrar antes del 01-03-2027 ni siquiera recuperando toda la holgura. Es el primer punto del cronograma donde el incumplimiento ya está determinado, no es un riesgo. PA-16 / PA-28 / PA-11: tres proveedores esperando el mismo paquete de definiciones de señales, con el freezing point de Inauco ya vencido. PA-27: el paro de febrero está a seis semanas y su alcance no está ni cerrado ni contratado. PA-08: se sigue fabricando el shelter de ambas salas sin la ingeniería constructiva aprobada.",
 "Rev14 — cambio 1: HARG (HIMA ARGENTINA) — LA ORDEN DE COMPRA SE COLOCÓ EL 20-11-2026 y el proveedor la ACEPTÓ EL 25-11-2026. PA-04 se CIERRA. El corrimiento de las actividades propias pasa de 63 a 72 días corridos, anclado en la aceptación, que es el arranque contractual efectivo del proveedor. Consecuencia: el CIERRE DEL CAMINO CRÍTICO se mueve del 24-05-2027 al 02-06-2027. Las tres postergaciones de la OC (premisas 01-11, 16-11 y hecho 20/25-11) costaron 23 días sobre el cierre del paquete.",
 "Rev14 — criterio de cálculo: el corrimiento se ancla en la ACEPTACIÓN del proveedor (25-11-26) y no en la fecha de la OC (20-11-26). Si HIMA Argentina cuenta su plazo desde la OC, el cierre se adelanta 5 días al 28-05-2027. Es la única fecha del paquete que hoy se sostiene sobre un cálculo de AESA y no sobre un documento del proveedor: corresponde pedir la reemisión del cronograma PSCH_CPF2 ahora que el contrato está en vigor.",
 "Rev14 — cambio 2: ABB PMS — se incorpora el informe de avance Nº 6 (E-2611027, 30-11-2026). Avance de noviembre 62% REAL contra 59% previsto. La Fabricación arrancó al 25% y la Configuración al 25% cuando se preveía 0%. El reparo es cualitativo: la única actividad física declarada en Fabricación es la platina para la maqueta del 16-12, mientras los tableros de SE#3 y SE#4 figuran en «continuar con el armado» entre los eventos del próximo mes. Con el fin de armado comprometido para el 17-12-26 y un pronóstico propio del 75% para fin de diciembre, la fecha no se sostiene. PA-18 reformulado.",
 "Rev14 — cambio 3: la PRUEBA DE INTEGRACIÓN PMS/CCM/PCS con maqueta se MUEVE de la semana del 30-11 al 16 Y 17 DE DICIEMBRE DE 2026. Con el cambio desaparece la colisión de witness que señalaba la Rev13 (dos FAT en Sorocaba y la integración en Buenos Aires el mismo día): PA-19 se CIERRA. ABB fabrica la platina específicamente para esta prueba.",
 "Rev14 — cambio 4: los PROCEDIMIENTOS DE FAT Y SAT del PMS se postergan por SEGUNDO MES CONSECUTIVO: el informe Nº6 los vuelve a ubicar en los eventos del próximo mes, con el mismo texto del Nº5. Arrastrando la cadena, la Rev.0 quedaría aprobada después de la FAT prevista para el 25-29/01/27. PA-21 sube a severidad ALTA.",
 "Rev14 — cambio 5: ABB SALAS — se incorpora el informe de avance Nº 7 (R-2631036_A, 10-12-2026). PRIMERAS FAT APROBADAS DEL PAQUETE: tableros 102-TGMT-001 y 102-TGMT-002 fabricados con FAT aprobada y tablero 102-CCM-005 fabricado con FAT aprobada. CCM-006 fabricado y en ensayos internos; CCM-007 en proceso final. Treinta documentos de calidad aprobados (procedimientos de END, soldadura y pintura, protocolos FAT y PIE de todos los equipos y de ambas salas).",
 "Rev14 — cambio 6: el SISTEMA UPS Y BATERÍAS quedó fabricado y su FAT (18-20/11, Santa Fe) se realizó CON OBSERVACIONES EN PROCESO DE RESOLUCIÓN, sin listado ni fecha de cierre. Es la única de las cuatro FAT del período que no cerró limpia. Nuevo PA-22.",
 "Rev14 — cambio 7: la SALA 3 entró en fabricación (etapa temprana, corte de perfiles estructurales) y la SALA 4 está al 40% de fabricación, ambas SIN LA INGENIERÍA CONSTRUCTIVA APROBADA. ABB la reclama por tercer mes consecutivo y la eleva a acción requerida de AESA para diciembre. PA-08 cambia de naturaleza: ya no es un freezing point vencido sino fabricación en marcha sobre ingeniería no liberada.",
 "Rev14 — cambio 8: DUCTOS DE BARRAS — avance real. Diseño 3D avanzado con definición de tramos, soportes y piezas de acople, e INGENIERÍA BÁSICA EMITIDA PARA APROBACIÓN. Ingeniería al 80% (100% previsto en diciembre). ABB requiere de AESA, dentro de diciembre, la aprobación de esa ingeniería y la confirmación del diseño de la conexión con los transformadores de Miron y de la soportería exterior. El subproveedor EAE (Turquía) sigue en «tbd» por tercer mes. PA-07 actualizado.",
 "Rev14 — cambio 9: CAT MIRON — el proveedor SOLICITÓ FAT PARCIAL el 02-12-2026. Da fecha a parte de los 14 puntos de retención del PIE Rev.A pero deja el resto sin convocar y confirma que la provisión se libera por lotes. Al 11-12-26, que es la fecha comprometida para la última entrega, no hay acta de recepción incorporada al expediente para ninguno de los cuatro lotes. Nuevo PA-23; PA-09 y PA-17 actualizados (la ventana para inspeccionar el taller de núcleos venció el 06-11-26 sin visita).",
 "Rev14 — cambio 10: CERTIFICACIÓN — ABB Salas programa para diciembre USD 1.380.029,55 en la OC 45089944971 y USD 377.156,58 en la 45089944973. Dos hitos quedan condicionados a acciones de AESA: USD 60.627,03 supeditado a la inspección de cajones en depósito ABB y USD 377.696,44 dependiente de la liberación de las FAT de CCM 6 y 7 y de los tiempos de gestión de la póliza de caución. Nuevo PA-24.",
 "ALERTA — PA-08: se está fabricando el shelter de ambas salas sin la ingeniería constructiva aprobada; cualquier comentario tardío se paga en retrabajo de estructura. PA-18: el armado del PMS no tiene avance físico de tableros y ABB sostiene el 17-12-26. PA-14: la carta de crédito de HPH venció el 30-10-26 sin emitirse, con la entrega DAP comprometida para el 15-12-26 y dos meses sin informe del proveedor. PA-05: hay cinco semanas de holgura sin usar entre la recepción de los tableros de HPH y el inicio de la adecuación de HARG, y es lo único recuperable del camino crítico.",
 "Rev13 — cambio 1: HARG — AESA informó que la orden de compra no salía esa semana sino la siguiente. Se adoptó el 16-11-2026 y el corrimiento pasó de 49 a 63 días. El cierre del camino crítico se movió del 10-05-2027 al 24-05-2027.",
 "Rev13 — cambio 2: ABB PMS — informe de avance Nº 5 (30-10-2026). Avance 54% contra 54% previsto. El armado de tableros NO arrancó en octubre y se llevó a noviembre, en MEHCCO S.A.; el acopio quedó verificado al 100% con inspección de AESA el 22-10-26 (acta IN-SAV-ABB-45953-261022) y certificado. Se sumaron PA-18, PA-20 y PA-21.",
 "Rev13 — cambio 3: ABB SALAS — informe de avance Nº 6 (04-11-2026). Hito: aprobada la ingeniería de detalle de TODOS los equipos para fabricación. Acopio de tableros auxiliares al 100% y de UPS al 98%. Se ratificaron las fechas objetivo 23-04-27 (SE#3) y 25-03-27 (SE#4).",
 "Rev7 — cambio 1: ABB PMS — se adopta el cronograma 5155-00-0007-VE-CO-PG-001 SEP-2026 (REV 0, 01-10-2026) y el informe de avance Nº 4 (E-2611027, 30-09-2026). El ARMADO DE TABLEROS se corre 4 semanas (11-09 → 09-10-26) pero el fin de armado (17-12-26) y la ENTREGA EN SHELTER (17-02-27) se sostienen: ABB absorbió el corrimiento.",
 "Rev7 — cambio 2: la GESTIÓN DE COMPRA DE MATERIALES del PMS pasa al 100% (switches de red, material S800 y tableros). La recepción de materiales cerró en septiembre al 100% contra un 70% previsto, y es lo que explica que el avance del mes supere al plan.",
 "Rev7 — cambio 3: las pruebas de maqueta integrada se desdoblan en MAQUETA CPF1 (19-23/10/26) y MAQUETA CPF2 (30/11 → 03/12/26, con INAUCO por la comunicación con el PCS). Queda fijada así la prueba de integración PCS↔PMS que en revisiones anteriores figuraba «a convenir»: PA-03 baja a severidad BAJA.",
 "Rev7 — cambio 4: nueva hoja «Avance a SEP-2026» con el avance ponderado del informe de ABB y el avance declarado por cada proveedor en su cronograma. Se suman PA-11 (definiciones que ABB reclama a AESA) y PA-12 (una FAT integral de 5 días frente a las dos ventanas de ensayos PMS del cronograma de salas).",
 "Rev6 — cambio 1: se incorpora la provisión CAT MIRON — TRANSFORMADORES (13 unidades en 5 órdenes de trabajo), según el cronograma de fabricación 5155-00-0022-VE-CO-PG-001 / ACAL-00102-EMBR-TRSEC-PP-X-0001 Rev.A (emitido 01-09-26, actualización del 29-09-26). Entregas escalonadas: OT 5209 (4×2000 kVA) y OT 5210 (2×1600 kVA) el 13-11-26 · OT 5212 (2×2000 kVA) el 27-11-26 · OT 5213 (3×500 kVA) el 04-12-26 · OT 5211 (2×2500 kVA) el 11-12-26.",
 "Rev6 — cambio 2: se suman PA-09 (las pruebas FAT de los transformadores NO están incluidas en el cronograma del proveedor y dependen de la agenda de un laboratorio externo) y PA-10 (los transformadores llegan 7 meses antes que los ductos de barras que los vinculan).",
 "CAT Miron — aclaraciones del emisor: los días del programa son DÍAS HÁBILES, no corridos; el acopio de «materiales gruesos» incluye los gabinetes de los transformadores; el cronograma se basa en compromisos con proveedores externos que pueden variar, en cuyo caso MIRON informará y emitirá una nueva revisión.",
 "CAT Miron — la fecha de la orden de compra no está consignada en el cronograma del proveedor: se toma como inicio el arranque de la ingeniería del primer lote (13-07-2026). A confirmar con Suministros.",
 "Rev5 — cambio 1: se adopta la actualización del cronograma ABB 5155-00-0009-VE-CO-PG-001_A del 21-09-2026, que reemplaza la del 21-08-2026. Se compararon ambos documentos tarea por tarea: 127 diferencias sobre 218 tareas.",
 "Rev5 — cambio 2: DUCTOS DE BARRAS — la entrega en sitio se atrasa 4 semanas (10-06-27 → 08-07-27) y pasa a ser el hito más tardío de todo el paquete. Origen: el insumo de AESA (layout + detalle de conexionado a trafo) se emitió el 18-09-26 en lugar del 29-08-26. Ver PA-07.",
 "Rev5 — cambio 3: SALAS SE#3 y SE#4 — los freezing points de ingeniería se corren (básica 11-09 → 25-09-26 · detalle 05-10 → 13-10-26), pero ABB mantiene las entregas: SE#3 ADELANTA su despacho EXW del 23-04 al 20-04-27 y SE#4 mantiene el 25-03-27. Ver PA-08.",
 "Rev5 — cambio 4: se agregan los hitos de FABRICACIÓN DEL SHELTER en ambas salas (SE#3 atrasada 3 semanas, SE#4 8 días) y de APROBACIÓN DE DISEÑO en los ductos de barras, que pasaron a ser determinantes. El PMS no registra cambios.",
 "Rev4 — cambio 1: se incorpora el cronograma de fabricación de INAUCO 5155-00-0029-VE-CA-PG-002 Rev.0 (14-09-2026), con el detalle por tablero (CPF2-PCS-SC-07a de 3 gabinetes, CPF2-PCS-SC-07b de 2 gabinetes, y los racks CPF-COM-07 y CPF-COM-SE3), sus PreFAT internos de taller y la liberación de pendientes.",
 "Rev4 — cambio 2: se adoptan las ACLARACIONES del pie del cronograma de Inauco: PRE iFAT del 10-02 al 26-03-27 (hito nuevo), FAT con el cliente del 29-03 al 22-04-27 (confirma la ventana de la Rev3) y LIBERACIÓN DE TABLEROS el 04-05-27 en camión de AESA — la entrega de Inauco se adelanta 13 días respecto de la Rev3 (17-05-27).",
 "Rev4 — cambio 3: HARG (HIMA Argentina) — al 29-09-2026 NO está colocada la orden de compra, por lo que el inicio de los trabajos se corre a principios de noviembre (02-11-2026). Se aplicó un corrimiento de 49 días corridos a todas las actividades PROPIAS de HARG; los hitos que son insumo de HPH (ya contratada) se mantienen en su fecha original.",
 "Rev4 — cambio 4: el CAMINO CRÍTICO se recalculó. Ya no cierra con la entrega de Inauco sino con la ENTREGA DEL ALCANCE HARG el 10-05-2027, que queda 6 días DESPUÉS de la liberación de los tableros de Inauco (04-05-27). Se incorporó la colocación de la OC de HARG como eslabón explícito de la cadena.",
 "ALERTA — PA-04: la OC de HIMA Argentina es hoy el ítem de mayor impacto del paquete: cada semana sin colocar corre una semana el cierre del sistema de seguridad. PA-05: la adecuación de HARG (08-02 → 19-03-27) se superpone con la Pre iFAT de Inauco y su IFAT termina después de la FAT SIS conjunta.",
 "Nota favorable: el corrimiento de HARG deja 2 semanas de holgura entre la recepción de los tableros de HPH en base Inauco (25-01-27) y el inicio de la adecuación (08-02-27), holgura que en la Rev3 no existía. Por eso PA-01 baja de severidad ALTA a MEDIA. Esa holgura no debe consumirse para absorber otros atrasos.",
 "Fechas no laborables declaradas por Inauco para la fabricación: 07 y 08-12-26 · 24 y 25-12-26 · 31-12-26 · 01-01-27 · 08 y 09-02-27. Días laborables de fabricación: 50.",
 "Reserva del emisor (crono. PG-002 Rev.0): las fechas son una estimación sobre las condiciones actuales y quedan sujetas a reprogramación por demoras en insumos, disponibilidad de stock de tarjetas/equipamiento de instrumentación y tiempos de importación o logística de componentes comerciales de alta complejidad.",
 "Rev3 — cambio: hito explícito de NACIONALIZACIÓN / DESPACHO DE ADUANA en HPH y anticipación de la prueba de integración PCS↔PMS a la ventana OCT-NOV 2026 (fecha a convenir).",
 "Rev2 — cambios: FAT EN FÁBRICA DE ORIGEN (Brasil, M&B) en las Salas SE#3 y SE#4; apertura del ACOPIO DE MATERIALES en hitos propios con hoja dedicada; separación de HIMA en HPH (Alemania) y HARG (Argentina).",
 "Fuentes Rev15: INAUCO informe de avance Nº1 C5155 - 129-008 (21-12-26, período 28-07 al 18-12-26) · minutas de las reuniones de lanzamiento de HIMA Argentina del 15, 16 y 21-12-26 (OC 4900123904) y correspondencia asociada del 20-11 al 22-12-26 · relevamiento AESA de tareas sobre gabinetes existentes (E. Grill, 16-12-26) con la planilla «CPF2 - Necesidad de reservas Rev6 ELE-INS-PIP» del 09-12-26 y la verificación de Pluspetrol del 14-12-26. Fuentes Rev14 vigentes: ABB PMS informe de avance Nº6 E-2611027 (30-11-26) · ABB Salas informe de avance Nº7 R-2631036_A (10-12-26) · información de AESA Suministros: OC de HIMA Argentina colocada el 20-11-26 y aceptada el 25-11-26 · pedido de FAT parcial de CAT Miron del 02-12-26. Fuentes anteriores vigentes: ABB PMS informe Nº5 (30-10-26) · ABB Salas informe Nº6 (04-11-26) · CAT Miron acta de inspección IN-FC-CAT-19082-261021 (21-10-26) y PIE 5155-00-0022-VE-CA-PE-001 Rev.A · ABB PMS 5155-00-0007-VE-CO-PG-001 SEP-2026 REV 0 (01-10-26) + informe de avance Nº4 E-2611027 (30-09-26) · CAT Miron 5155-00-0022-VE-CO-PG-001 Rev.A (act. 29-09-26) · ABB Salas y Ductos 5155-00-0009-VE-CO-PG-001 REV 0 «Para construcción» (14-10-26) · ABB PMS 5155-00-0007-VE-CO-PG-001_REV B (.mpp) · Inauco 5155-00-0029-VE-CO-PG-001-A Rev.A (24-08-26) y 5155-00-0029-VE-CA-PG-002 Rev.0 (14-09-26) · HPH 103618-Schedule 16-08-26 · HARG PSCH_CPF2_Rev3 (04-09-26) con corrimiento +72 d, A REEMITIR por el proveedor.",
 "Los hitos de FAT en fábrica de origen (Brasil) son witness de AESA y anteceden a la FAT del shelter completo; no deben confundirse entre sí.",
 "Estado (plan): se calcula contra la fecha de corte. 'Cumplido s/plan' = la fecha planificada ya venció y debe confirmarse el cumplimiento real con el proveedor; 'En curso' = en ejecución; 'Pendiente' = aún no inició.",
 "Las columnas Fecha real / % avance / Estado real / Observaciones quedan en blanco para la carga de seguimiento periódico (reporte a PPSA).",
 "Los hitos se ordenan cronológicamente dentro de cada provisión y se renumeran (H01, H02, ...). Marcas: ◆ = hito del camino crítico · ⚠ = punto de atención · fondo naranja = acopio de materiales.",
]
INTERFASES=[
 "CAMINO CRÍTICO DEL PROYECTO: HPH (Alemania) → nacionalización → HARG (adecuación, programación, FAT e IFAT) → Inauco (FAT SIS y liberación). Cierra el 02-06-27 con la entrega del alcance HARG, sin cambio respecto de la Rev14. Ver hoja 'Camino crítico'.",
 "LA RESTRICCIÓN QUE MANDA: Inauco necesita los TABLEROS DE HIMA TERMINADOS el 16/02/27 para iniciar su Pre-iFAT (condición explícita del informe Nº1). Con el plan vigente la adecuación de HARG termina el 11/04/27 —54 días tarde— y aun arrancándola el 18/01/27 cerraría el 01/03/27, dos semanas tarde. Es el primer incumplimiento ya determinado del cronograma.  ⚠ PA-05",
 "AESA → HARG: la OC 4900123904 de SERVICIOS DEL SISTEMA DE SEGURIDAD fue colocada el 20/11/26 y aceptada el 25/11/26. Proyecto lanzado con KOM el 15 y 16/12 y reunión técnica 2 el 21/12. El CRONOGRAMA DETALLADO del proveedor está comprometido para fines de diciembre o la primera semana de enero: hasta entonces las fechas de HARG son un cálculo de AESA.  ✔ PA-04 cerrado",
 "AESA → HARG: hay una SEGUNDA ORDEN DE COMPRA EN NEGOCIACIÓN y puntos del alcance en condición de HOLD. Conviene cerrarla antes de que HIMA emita el cronograma de enero, para que éste cubra el alcance completo.  ⚠ PA-26",
 "HPH → entrega DAP Ezeiza AEROPUERTO (15/12/26) → despacho hacia INAUCO informado por AESA en la KOM del 16/12 → APERTURA E INSPECCIÓN CONJUNTA AESA/HIMA/PPSA/Inauco, fecha tentativa la semana del 18/01/27. El DESTINO NO ESTÁ CERRADO: base Inauco o laboratorio de HIMA Argentina. Define dónde se hacen las seis semanas de adecuación.  ⚠ PA-01",
 "HPH → AESA: dos meses y medio sin informe de avance. La única noticia de los tableros del período llegó por boca de AESA en una reunión con otro proveedor. Falta el acta de la inspección de fábrica, la documentación de embarque y el tracking.  ⚠ PA-15",
 "AESA → HPH: Letter of Credit de la orden de compra ampliada. El plazo pedido era el 30/10/26 y lleva ocho semanas vencido.  ⚠ PA-14",
 "HARG ↔ Inauco → adecuación de los tableros de marshalling (6 semanas), superpuesta con la Pre-iFAT de Inauco (16/02 → 23/03/27) sobre los mismos tableros y en el mismo taller.  ⚠ PA-05 / PA-02",
 "HARG ↔ Inauco → la FAT de HARG (07-09/05/27) y su IFAT (12-23/05/27) quedan ENTERAMENTE DESPUÉS del cierre de la FAT SIS conjunta (26/04/27), y el alcance HARG cierra el 02/06/27, veintinueve días después de la liberación de tableros de Inauco (04/05/27). AESA pidió en la KOM priorizar la FAT de hardware y evaluar ajustes de la iFAT.  ⚠ PA-05",
 "AESA Ingeniería → INAUCO: freezing point de configuración VENCIDO el 07/12/26. Faltan la filosofía de operación de CPF2, el databook de vendors, la documentación de HIMA (tabla Modbus y configuración) y el listado de alarmas de SCADA. Vencen además el 31/12/26 la definición de las nuevas señales del IN-LS-001 y la tabla Modbus del PMS.  ⚠ PA-16",
 "AESA Suministros → INAUCO: tres cotizaciones de adicionales sin OC (P00208, P00209 y P00214), con límite 31/12/26. El Adicional 2 incluye barreras que deben montarse en el tablero 7A, que es el de menor holgura del cronograma.  ⚠ PA-25",
 "AESA Suministros → INAUCO: OC de mano de obra de campo pendiente de emisión, necesaria antes del inicio de las tareas en yacimiento el 18/05/27.  ⚠ PA-16",
 "ABB PMS ↔ Inauco → la PRUEBA DE INTEGRACIÓN PCS↔PMS NO SE EJECUTÓ. Prevista el 01-02/12/26, movida por ABB al 16/12 y finalmente reprogramada POR AESA a enero o febrero de 2027, sin fecha. Requiere la tabla Modbus del PMS antes del 31/12/26.  ⚠ PA-03 REABIERTO · PA-20",
 "AESA Ingeniería → TRES PROVEEDORES A LA VEZ: el mismo paquete de definiciones de señales —señales cableadas con borneras, mapa Modbus, mapas Profinet, matrices de causa y efecto, lista de I/O, filosofía de operación y listado de alarmas— lo esperan ABB para configurar el PMS, Inauco para cerrar su configuración y HIMA para arrancar la ingeniería del SIS. Conviene resolverlo una sola vez.  ⚠ PA-11 / PA-16 / PA-28",
 "AESA Ingeniería → HARG: seis de los diez documentos a enviar están EN ELABORACIÓN — diagramas de conexionado de campo PSS y ESD, lista de I/O, lista de I/O de Generación y las tres matrices causa-efecto. Son los que gobiernan la programación del SIS.  ⚠ PA-28",
 "AESA Construcciones ↔ HARG → PARO DE PLANTA DE FEBRERO DE 2027: cinco intervenciones dentro del paro sobre los shelters INS004 e INS005 y doce fuera de él. Alcance no cerrado, no contratado y declarado por HIMA como no identificado en el alcance inicial. Falta decidir, gabinete por gabinete, si se monta bornera frontera de campo.  ⚠ PA-27",
 "PLUSPETROL → AESA → HARG: las reservas del gabinete 600-SSS-MC-001 de la zona de Generación llevan ONCE MESES sin definición, con cuatro pedidos sin respuesta. AESA no compró hardware ni contrató adecuación para ese gabinete. Faltan bornes de marshalling, cableado de cruzada FTA-borneras y alimentaciones para cinco transmisores AT.  ⚠ PA-29",
 "HARG → comisionado: el RACK 7 fue destacado en la reunión técnica del 21/12 como necesario para determinadas actividades de comisionado previas al paro de planta. Falta definir la secuencia de montaje, conexionado e integración.  ⚠ PA-27",
 "Inauco → LIBERACIÓN DE TABLEROS el 04/05/27 en camión de AESA, ratificada sin desvío para los cinco equipos. Los racks CPF-COM-SE3 y CPF-COM-SE4 se entregan SIN CABLEAR porque no serán instalados.  ✔ PA-06 cerrado",
 "AESA Calidad → ABB Salas: FAT realizadas — UPS 18-20/11 en Santa Fe (aprobada CON OBSERVACIONES abiertas), TGMT 30/11-04/12 en Sorocaba (APROBADA) y CCM-005 (APROBADA). Pendientes: CCM-006 y 007, y tableros auxiliares. Sin informe nuevo de ABB en el período.  ⚠ PA-22",
 "ABB PMS → entrega de equipamiento en shelter (17/02/27): el armado de tableros no tiene avance físico reportado y la prueba de la maqueta del 16/12, para la que ABB fabricaba la platina, no se realizó.  ⚠ PA-18",
 "ABB PMS ↔ ABB Salas → FAT INTEGRAL del shelter EN PLANTA SHELTERISTA (5 días acordados, protocolo sin fecha de emisión) frente a las dos ventanas de ensayos PMS del cronograma de salas (SE#4 03-09/03 y SE#3 30/03-06/04/27).  ⚠ PA-12",
 "AESA Ingeniería → ABB Ductos: aprobación de la INGENIERÍA BÁSICA de los ductos y confirmación del diseño de la conexión con los transformadores de Miron y de la soportería exterior. Sin novedades en el período.  ⚠ PA-07",
 "AESA → aprobación de la INGENIERÍA CONSTRUCTIVA DE LAS SALAS: sigue pendiente, con la fabricación ya iniciada en ambos shelters.  ⚠ PA-08",
 "AESA → ABB Salas: suministro de los equipos físicos de CONTROL DE ACCESO, 04/01/27 para SE#4 —en una semana— y 13/02/27 para SE#3.  ⚠ PA-13",
 "AESA Calidad / Finanzas → ABB Salas: inspección de cajones en depósito ABB y gestión de la póliza de caución, de las que dependen USD 438.323,47 de la certificación de diciembre.  ⚠ PA-24",
 "CAT MIRON → AESA Calidad: FAT PARCIAL solicitada el 02/12/26, con alcance sin definir, y el resto de los 14 puntos de retención del PIE Rev.A sin convocar. Sin novedades desde entonces y sin acta de recepción en el expediente para ninguno de los cuatro lotes.  ⚠ PA-23 / PA-09 / PA-17 / PA-10",
]
# Rev15: HARG ya tiene contrato (OC 4900123904 del 20-11-26, aceptada el 25-11-26): el override deja de aplicar
INICIO_OVR={"HARG — HIMA Argentina · ingeniería, programación y FAT":"20/11/2026"}
# la entrega de una provisión no siempre es el fin más tardío: en Inauco la configuración
# post-FAT se extiende 13 días más allá de la liberación de los tableros
ENTREGA_OVR={"Inauco — PCS / SCADA / Comunicaciones":date(2027,5,4),
             # Rev15: las intervenciones sobre gabinetes existentes se extienden hasta junio,
             # pero la entrega del alcance contratado de HARG sigue siendo el cierre del IFAT
             "HARG — HIMA Argentina · ingeniería, programación y FAT":date(2027,6,2)}
def entrega_de(name,ms): return ENTREGA_OVR.get(name) or max(m[3] for m in ms)
NAVY="1F3864"; HEAD="37474F"; CPFILL="FFEBEE"; PAFILL="FFF9C4"
thin=Side(style="thin",color="D9D9D9"); B=Border(thin,thin,thin,thin)
EST_FILL={"Cumplido s/plan":"2E7D32","En curso":"EF6C00","Pendiente":"90A4AE"}
SEV_FILL={"ALTA":"C62828","MEDIA":"EF6C00","BAJA":"2E7D32"}
def estado(ini,fin):
    if fin < HOY: return "Cumplido s/plan"
    if ini <= HOY <= fin: return "En curso"
    return "Pendiente"
def cell(ws,r,c,v,fill=None,color="000000",bold=False,size=9,center=False,wrap=False):
    cc=ws.cell(r,c,v); cc.font=Font(bold=bold,color=color,size=size)
    if fill: cc.fill=PatternFill("solid",fgColor=fill)
    cc.alignment=Alignment(horizontal="center" if center else "left",vertical="center",wrap_text=wrap)
    cc.border=B; return cc

# ordenar cronológicamente y renumerar
ORD=[]
for (name,ven,col,ms) in PROV:
    ms2=sorted(ms,key=lambda m:(m[1],m[2]))
    ORD.append((name,ven,col,[(f"H{i+1:02d}",)+m for i,m in enumerate(ms2)]))
PROV=ORD

def month_list(a,b):
    out=[];y,m=a.year,a.month
    while (y<b.year) or (y==b.year and m<=b.month):
        out.append((y,m)); m+=1
        if m>12: m=1;y+=1
    return out
MESES=month_list(D(2026,5,1),D(2027,7,1))
M3=['','Ene','Feb','Mar','Abr','May','Jun','Jul','Ago','Sep','Oct','Nov','Dic']

wb=openpyxl.Workbook()

# ---------------- Hoja 1: Resumen Ejecutivo ----------------
ws=wb.active; ws.title="Resumen Ejecutivo"
ws.merge_cells("A1:K1"); cell(ws,1,1,f"CRONOGRAMA EJECUTIVO — PROVISIONES CRÍTICAS CPF-2  ·  {REV} · {FECHA}",NAVY,"FFFFFF",True,13,True); ws.row_dimensions[1].height=24
ws.merge_cells("A2:K2"); cell(ws,2,1,"Seguimiento para PPSA · Corte de alcance: hasta la ENTREGA DE EQUIPOS / del alcance (excluye montaje en planta, SAT, precom/comisionado y PEM)",None,"555555",False,9)
ws.merge_cells("A3:K3"); cell(ws,3,1,f"Fecha de corte del estado: {HOY.strftime('%d/%m/%Y')}   ·   CAMINO CRÍTICO (sistemas): HPH → HARG → Inauco, cierre 02/06/2027 (sin cambio respecto de la Rev14)   ·   ÚLTIMA ENTREGA DEL PAQUETE: ductos de barras 08/07/2027   ·   NUEVO: INAUCO PRESENTÓ SU PRIMER INFORME — ingeniería 95%, hardware inspeccionado, SCADA 64% y PLC 45%, entrega 04/05/2027 EN PLAZO   ·   ALERTA DE SECUENCIA: Inauco necesita los tableros de HIMA TERMINADOS el 16/02/2027 y la adecuación de HARG no cierra antes del 01/03/2027   ·   HARG en marcha: KOM 15 y 16/12, cronograma del proveedor comprometido para la primera semana de enero   ·   {sum(1 for p in PUNTOS if not p["tit"].startswith("CERRADO"))} puntos de atención ABIERTOS de PA-01 a PA-29 (PA-04, PA-06 y PA-19 cerrados · PA-03 REABIERTO)",None,"C62828",True,9)
hdr=["Proveedor","Provisión","Inicio contrato","Entrega","Hitos","Cumplidos s/plan","En curso","Pendientes","% avance plan","Próximo hito","Fecha próx. hito"]
for j,h in enumerate(hdr): cell(ws,5,1+j,h,HEAD,"FFFFFF",True,9,True,True)
ws.row_dimensions[5].height=30
r=6
for (name,ven,col,ms) in PROV:
    tot=len(ms); cum=sum(1 for m in ms if estado(m[2],m[3])=="Cumplido s/plan")
    enc=sum(1 for m in ms if estado(m[2],m[3])=="En curso"); pen=tot-cum-enc
    entrega=entrega_de(name,ms); prox=next((m for m in ms if m[3]>=HOY), None)
    en_cp=any((name,m[1]) in CP_MARK for m in ms)
    cell(ws,r,1,ven,col,"FFFFFF",True,9,True)
    cell(ws,r,2,("◆ "if en_cp else "")+name,(CPFILL if en_cp else None),"000000",True,9,False,True)
    ini_txt=INICIO_OVR.get(name)
    if ini_txt: cell(ws,r,3,ini_txt,"FFF9C4","C62828",True,9,True)
    else: cell(ws,r,3,min(m[2] for m in ms).strftime("%d/%m/%Y"),None,"000000",False,9,True)
    cell(ws,r,4,entrega.strftime("%d/%m/%Y"),"1F3864","FFFFFF",True,9,True)
    cell(ws,r,5,tot,None,"000000",False,9,True)
    cell(ws,r,6,cum,"2E7D32","FFFFFF",True,9,True)
    cell(ws,r,7,enc,"EF6C00","FFFFFF",True,9,True)
    cell(ws,r,8,pen,"90A4AE","FFFFFF",True,9,True)
    cell(ws,r,9,f"{100*cum/tot:.0f}%",None,"000000",True,10,True)
    cell(ws,r,10,(prox[1] if prox else "—"),None,"000000",False,8.5,False,True)
    cell(ws,r,11,(prox[3].strftime("%d/%m/%Y") if prox else "—"),None,"C62828",True,9,True)
    ws.row_dimensions[r].height=28; r+=1
for c,w in zip("ABCDEFGHIJK",[9,48,14,13,7,15,10,12,13,44,15]): ws.column_dimensions[c].width=w
r+=1
cell(ws,r,1,"◆  Provisiones que integran el CAMINO CRÍTICO del proyecto (ver hoja 'Camino crítico')",CPFILL,"C62828",True,9,False,True)
ws.merge_cells(start_row=r,start_column=1,end_row=r,end_column=11); r+=2
cell(ws,r,1,"Interfases clave entre provisiones",None,NAVY,True,11); r+=1
for t in INTERFASES:
    cell(ws,r,1,"• "+t,None,"000000",t.startswith("CAMINO"),9,False,True); ws.merge_cells(start_row=r,start_column=1,end_row=r,end_column=11); ws.row_dimensions[r].height=16; r+=1

# ---------------- Hoja 2: Cronograma Ejecutivo ----------------
cw=wb.create_sheet("Cronograma Ejecutivo")
cw.merge_cells("A1:K1"); cell(cw,1,1,f"CRONOGRAMA EJECUTIVO POR HITOS  ·  {REV} · {FECHA}",NAVY,"FFFFFF",True,12,True); cw.row_dimensions[1].height=22
cw.merge_cells("A2:K2"); cell(cw,2,1,"Hitos ordenados cronológicamente.  ◆ = camino crítico · ⚠ PA-xx = punto de atención (ver hoja) · fondo naranja = acopio.  Columnas de seguimiento para carga periódica.",None,"555555",False,9)
H2=["Nº","Hito ejecutivo","Inicio","Fin","Crítico","Camino crítico","Estado (plan)","Fecha real","% avance","Estado real","Observaciones"]
r=4
for (name,ven,col,ms) in PROV:
    cw.merge_cells(start_row=r,start_column=1,end_row=r,end_column=11)
    cell(cw,r,1,f"▶  {name}   ·   {ven}   ·   Entrega: {entrega_de(name,ms).strftime('%d/%m/%Y')}",col,"FFFFFF",True,10)
    cw.row_dimensions[r].height=18; r+=1
    for j,h in enumerate(H2): cell(cw,r,1+j,h,HEAD,"FFFFFF",True,8.5,True,True)
    cw.row_dimensions[r].height=26; r+=1
    for (cod,hito,ini,fin,crit,obs,acop) in ms:
        est=estado(ini,fin); cp=(name,hito) in CP_MARK; pa=PA_MARK.get((name,hito))
        base = CPFILL if cp else ("FFF3E0" if acop else None)
        cell(cw,r,1,cod,None,"333333",True,8.5,True)
        cell(cw,r,2,("◆ " if cp else "")+hito,base,"000000",crit==1,9,False,True)
        cell(cw,r,3,ini.strftime("%d/%m/%Y"),None,"1F3864",False,8.5,True)
        cell(cw,r,4,fin.strftime("%d/%m/%Y"),None,"1F3864",crit==1,8.5,True)
        cell(cw,r,5,"SÍ" if crit else "",("C62828" if crit else None),"FFFFFF" if crit else "000000",True,8.5,True)
        cell(cw,r,6,"◆" if cp else "",(CPFILL if cp else None),"C62828",True,10,True)
        cell(cw,r,7,est,EST_FILL[est],"FFFFFF",True,8.5,True)
        av=AVANCE_REAL.get((name,hito))
        cell(cw,r,8,"",None,"000000",False,9,True)                       # fecha real
        if av:
            pc=av[0]; ok = pc=="100%"
            cell(cw,r,9,pc,("2E7D32" if ok else ("EF6C00" if pc!="0%" else None)),
                 ("FFFFFF" if pc!="0%" else "555555"),True,9,True)        # % avance real
            cell(cw,r,10,av[1],None,("2E7D32" if ok else "555555"),ok,8.5,True)
        else:
            for k in (9,10): cell(cw,r,k,"",None,"000000",False,9,True)
        txt=(f"⚠ {pa} · " if pa else "")+obs
        cell(cw,r,11,txt,(PAFILL if pa else None),("C62828" if pa else "555555"),bool(pa),8.5,False,True)
        r+=1
    r+=1
for c,w in zip("ABCDEFGHIJK",[6,60,12,12,8,13,16,12,10,14,50]): cw.column_dimensions[c].width=w
cw.freeze_panes="A4"

# ---------------- Hoja 3: Camino crítico ----------------
kw=wb.create_sheet("Camino crítico")
kw.merge_cells("A1:H1"); cell(kw,1,1,f"CAMINO CRÍTICO DEL PROYECTO  ·  {REV} · {FECHA}",NAVY,"FFFFFF",True,12,True); kw.row_dimensions[1].height=22
kw.merge_cells("A2:H2"); cell(kw,2,1,"Cadena crítica HPH (HIMA Paul Hildebrandt, Alemania) → HARG (HIMA Argentina) → Inauco (PCS/SIS): la secuencia que gobierna la fecha de entrega del sistema de control y seguridad. Rev15: la fecha de cierre no se movió (02-06-2027), pero el informe Nº1 de Inauco incorpora una restricción intermedia más dura —los tableros de HIMA terminados el 16-02-2027— que la cadena no puede satisfacer. Ver PA-05.",None,"555555",False,9,False,True)
kw.row_dimensions[2].height=26
KH=["Nº","Proveedor","Actividad / hito de la cadena","Inicio","Fin","Días","Predecesor","Observación / riesgo"]
for j,h in enumerate(KH): cell(kw,4,1+j,h,HEAD,"FFFFFF",True,9,True,True)
kw.row_dimensions[4].height=26
VENCOL={"HPH":"6A1B9A","HARG":"00838F","Inauco":"1565C0","HPH→Inauco":"4527A0","AESA→HARG":"C62828"}
r=5
for (n,ven,act,ini,fin,pred,nota) in CADENA:
    est=estado(ini,fin); dur=(fin-ini).days+1
    warn = nota.startswith("⚠") or "HITO FINAL" in nota
    cell(kw,r,1,n,None,"333333",True,9,True)
    cell(kw,r,2,ven,VENCOL.get(ven,"37474F"),"FFFFFF",True,9,True)
    cell(kw,r,3,act,(PAFILL if nota.startswith("⚠") else CPFILL),"000000",True,9.5,False,True)
    cell(kw,r,4,ini.strftime("%d/%m/%Y"),None,"1F3864",False,9,True)
    cell(kw,r,5,fin.strftime("%d/%m/%Y"),None,"1F3864",True,9,True)
    cell(kw,r,6,dur,None,"000000",False,9,True)
    cell(kw,r,7,pred,None,"555555",False,9,True)
    cell(kw,r,8,nota,None,("C62828" if warn else "555555"),warn,8.5,False,True)
    kw.row_dimensions[r].height=20; r+=1
for c,w in zip("ABCDEFGH",[6,13,62,13,13,8,13,60]): kw.column_dimensions[c].width=w
r+=2
# --- sensibilidad al corrimiento de la OC de HARG ---
cell(kw,r,1,"Qué costó cada postergación de la OC de HIMA Argentina (OC colocada el 20-11-26, aceptada el 25-11-26)",None,NAVY,True,11)
kw.merge_cells(start_row=r,start_column=1,end_row=r,end_column=8); r+=1
cell(kw,r,1,"La provisión no tenía holgura: cada día de demora en la OC se trasladó día por día al cierre del camino crítico. El cuadro compara las premisas que se fueron tomando contra el hecho consumado.",None,"555555",False,9,False,True)
kw.merge_cells(start_row=r,start_column=1,end_row=r,end_column=8); r+=1
SH2=["Revisión / escenario","Fecha de OC tomada","Inicio de trabajos","Adecuación de tableros","FAT HARG","IFAT HARG","CIERRE DEL ALCANCE HARG"]
for j,h in enumerate(SH2): cell(kw,r,1+j,h,HEAD,"FFFFFF",True,8.5,True,True)
kw.row_dimensions[r].height=26; r+=1
import datetime as _dt
_B=D(2026,9,14)
for sh,ocd,lab,real in [(49,D(2026,11,1),"Rev9 a Rev12 — premisa: OC el 01-11-26",False),
                        (63,D(2026,11,16),"Rev13 — premisa: OC el 16-11-26",False),
                        (72,D(2026,11,25),"Rev14 y Rev15 — HECHO: OC 4900123904 del 20-11-26, aceptada 25-11-26",True)]:
    f=lambda d: (d+_dt.timedelta(sh)).strftime("%d/%m/%Y")
    base = real
    fill = "FFCDD2" if base else "F5F5F5"
    cell(kw,r,1,lab,fill,("C62828" if base else "777777"),True,9,False,True)
    cell(kw,r,2,ocd.strftime("%d/%m/%Y"),fill,"000000",True,9,True)
    cell(kw,r,3,f(D(2026,9,14)),fill,"000000",False,9,True)
    cell(kw,r,4,f(D(2026,12,21))+" → "+f(D(2027,1,29)),fill,"000000",False,8.5,True)
    cell(kw,r,5,f(D(2027,2,24))+" → "+f(D(2027,2,26)),fill,"000000",False,8.5,True)
    cell(kw,r,6,f(D(2027,3,1))+" → "+f(D(2027,3,12)),fill,"000000",False,8.5,True)
    cell(kw,r,7,f(D(2027,3,22)),fill,("C62828" if base else "777777"),True,9.5,True)
    r+=1
cell(kw,r,1,"Las tres postergaciones de la OC costaron 23 días sobre el cierre del paquete (10-05-27 → 02-06-27). Pero la fecha que hoy aprieta no es ésa: Inauco necesita los tableros de HIMA TERMINADOS el 16-02-2027 para iniciar su Pre-iFAT, y la adecuación de HARG no puede cerrar antes del 01-03-2027 ni siquiera recuperando toda la holgura. Ver PA-05.",
     "FFF9C4","B8860B",True,9,False,True); kw.merge_cells(start_row=r,start_column=1,end_row=r,end_column=8); r+=2
for txt in [
 "Duración total de la cadena crítica: 10-07-2026 → 02-06-2027 (327 días corridos desde el inicio de HPH).",
 "El eslabón 11 (COLOCACIÓN DE LA OC DE HIMA ARGENTINA) quedó CUMPLIDO: OC del 20-11-2026 y aceptación del proveedor del 25-11-2026. El corrimiento de las actividades propias de HARG se fija en 72 días corridos contados desde esa aceptación, que es el arranque contractual efectivo. Si HIMA cuenta su plazo desde la fecha de la OC y no desde la aceptación, el cierre se adelanta 5 días al 28-05-27: a confirmar con el cronograma que el proveedor debe reemitir ahora que tiene contrato.",
 "El cierre del camino crítico pasó de la ENTREGA DEL ALCANCE HARG el 24-05-2027 (Rev13) al 02-06-2027. La liberación de tableros de Inauco se mantiene el 04-05-27: el paquete de sistemas cierra 29 días después de que los tableros salgan de la base de Inauco.",
 "LA RESTRICCIÓN QUE MANDA CAMBIÓ DE LUGAR. Hasta la Rev14 la fecha que gobernaba era el cierre del alcance HARG, el 02-06-2027. El informe Nº1 de Inauco introduce una condición anterior y más dura: «los tableros de HIMA son necesarios para la FAT y deben estar finalizados para el inicio de la Pre-iFAT (16/02/2027)». Con el plan vigente la adecuación termina el 11-04-27, 54 días tarde. Arrancándola el 18-01-27, apenas recibidos los tableros, cerraría el 01-03-27: aun así, dos semanas tarde. Para llegar al 16-02 habría que empezar el 05-01-27, con los tableros todavía en aduana. Ver PA-05.",
 "La holgura entre la apertura conjunta de los gabinetes de HPH (semana del 18-01-27) y el inicio de la adecuación de HARG (03-03-27) sigue siendo el único margen recuperable sin pedirle nada a ningún proveedor, pero ya no alcanza para cerrar el desfase: sólo lo reduce de 54 a 13 días.",
 "Los eslabones 13, 16, 19 y 22 concentran hoy el riesgo del proyecto (PA-05): adecuación de los tableros de marshalling, FAT e IFAT de HARG y cierre de su alcance. Cerrado el eslabón 11, el riesgo deja de ser contractual y pasa a ser de secuencia.",
 "Los eslabones 14, 15 y 17 (configuración de Inauco, Pre-iFAT y FAT con el cliente) ya no son neutros: el eslabón 15 arranca el 16-02-27 y REQUIERE los tableros de HIMA terminados, que la cadena no puede entregar antes del 01-03-27 en el mejor escenario. Comparten además taller y tableros con HARG durante seis semanas.",
 "El resto de las provisiones ABB (Salas SE#3 y SE#4, PMS y Ductos de barras) corren por caminos propios. ATENCIÓN: el DUCTO DE BARRAS entrega el 08-07-27, cinco semanas después del cierre de esta cadena y con el plazo del subproveedor todavía sin confirmar. Es un equipo de montaje, no de sistema, pero es la última entrega del paquete y condiciona la energización.",
]:
    cell(kw,r,1,"• "+txt,None,"000000",False,9,False,True); kw.merge_cells(start_row=r,start_column=1,end_row=r,end_column=8); kw.row_dimensions[r].height=16; r+=1

# ---------------- Hoja 4: Puntos de atención ----------------
pw=wb.create_sheet("Puntos de atención")
pw.merge_cells("A1:B1"); cell(pw,1,1,f"PUNTOS DE ATENCIÓN  ·  {REV} · {FECHA}",NAVY,"FFFFFF",True,12,True); pw.row_dimensions[1].height=22
pw.merge_cells("A2:B2"); cell(pw,2,1,"Fechas de los cronogramas de los proveedores que, contrastadas entre sí, resultan poco probables o requieren definición. Se informan a PPSA para su seguimiento.",None,"555555",False,9)
CAMPOS=[("Interfase","inter"),("Fecha / premisa del plan","plan"),("Riesgo identificado","riesgo"),
        ("Impacto sobre el camino crítico","impacto"),("Fecha realista estimada","real"),("Acción recomendada","accion")]
r=4
for p in PUNTOS:
    pw.merge_cells(start_row=r,start_column=1,end_row=r,end_column=2)
    cell(pw,r,1,f"{p['cod']}  ·  {p['tit']}",SEV_FILL[p['sev']],"FFFFFF",True,11,False,True)
    pw.row_dimensions[r].height=22; r+=1
    cell(pw,r,1,"Severidad",None,"333333",True,9); cell(pw,r,2,p['sev'],SEV_FILL[p['sev']],"FFFFFF",True,9,True); r+=1
    for lab,k in CAMPOS:
        cell(pw,r,1,lab,"ECEFF1","333333",True,9,False,True)
        cell(pw,r,2,p[k],(PAFILL if k in ("riesgo","impacto") else None),"000000",k in ("riesgo","impacto"),9,False,True)
        pw.row_dimensions[r].height=max(16,14*(1+len(p[k])//95)); r+=1
    r+=1
pw.column_dimensions['A'].width=32; pw.column_dimensions['B'].width=125

# ---------------- Hoja: Comparativo entre provisiones ----------------
cw2=wb.create_sheet("Comparativo provisiones")
cw2.merge_cells("A1:H1"); cell(cw2,1,1,f"COMPARATIVO ENTRE PROVISIONES  ·  {REV} · {FECHA}",NAVY,"FFFFFF",True,12,True); cw2.row_dimensions[1].height=22
cw2.merge_cells("A2:H2"); cell(cw2,2,1,"Estado de las ocho provisiones críticas: revisión vigente del cronograma, fecha de entrega, corrimientos, avance declarado, informe de avance e insumo de AESA pendiente.",None,"555555",False,9)
CH=["Provisión","Cronograma vigente","Estado del documento","Entrega","Cambio respecto de la revisión anterior","Avance declarado","Informe de avance","Insumo de AESA pendiente"]
for j,h in enumerate(CH): cell(cw2,4,1+j,h,HEAD,"FFFFFF",True,8.5,True,True)
cw2.row_dimensions[4].height=30
r=5
for (nm,cro,est,ent,cam,av,inf,ins) in COMPARATIVO:
    sinf = inf.startswith("—")
    cell(cw2,r,1,nm,None,"000000",True,9,False,True)
    cell(cw2,r,2,cro,None,"1F3864",False,8.5,True)
    cell(cw2,r,3,est,("2E7D32" if "construcción" in est else None),("FFFFFF" if "construcción" in est else "555555"),True,8.5,True)
    cell(cw2,r,4,ent,"1F3864","FFFFFF",True,9,True)
    cell(cw2,r,5,cam,None,("C62828" if ("SIN CONFIRMAR" in cam or "no" in cam[:3]) else "000000"),False,8.5,False,True)
    cell(cw2,r,6,av,None,"000000",True,8.5,False,True)
    cell(cw2,r,7,inf,("C62828" if sinf else "2E7D32"),"FFFFFF",True,8.5,True)
    cell(cw2,r,8,ins,"FFF9C4","B8860B",False,8.5,False,True)
    cw2.row_dimensions[r].height=max(26,12*(1+len(ins)//46)); r+=1
r+=1
cell(cw2,r,1,"Observaciones del comparativo",None,NAVY,True,11); r+=1
for (tit,txt) in COMPARATIVO_OBS:
    cell(cw2,r,1,tit,"ECEFF1","333333",True,9,False,True)
    cell(cw2,r,2,txt,None,"000000",False,8.5,False,True)
    cw2.merge_cells(start_row=r,start_column=2,end_row=r,end_column=8)
    cw2.row_dimensions[r].height=max(16,12*(1+len(txt)//120)); r+=1
for c,w in zip("ABCDEFGH",[34,19,17,13,38,24,16,44]): cw2.column_dimensions[c].width=w
cw2.freeze_panes="A5"

# ---------------- Hoja: Avance a NOV-2026 ----------------
vw=wb.create_sheet("Avance a DIC-2026")
vw.merge_cells("A1:G1"); cell(vw,1,1,f"AVANCE A DICIEMBRE 2026  ·  {REV} · {FECHA}",NAVY,"FFFFFF",True,12,True); vw.row_dimensions[1].height=22
vw.merge_cells("A2:G2"); cell(vw,2,1,"Informes del período: INAUCO Nº 1 (C5155 - 129-008, 21-12-2026, el primero de toda la gestión) y minutas de las reuniones de lanzamiento de HIMA Argentina del 15, 16 y 21-12-2026, más el relevamiento de tareas sobre gabinetes existentes del 16-12-2026. Vigentes del período anterior: ABB PMS Nº 6 (E-2611027, 30-11-2026) y ABB Salas Eléctricas Nº 7 (R-2631036_A, 10-12-2026). De períodos anteriores: HPH / HIMA Alemania Nº 1 (15-10-2026) y CAT Miron acta de inspección Nº 1 (21-10-2026).",None,"555555",False,9)
r=4
cell(vw,r,1,"1 · ABB SALAS ELÉCTRICAS — avance ponderado por paquete (informe Nº 7, 10-12-2026)",None,NAVY,True,11); r+=1
SH=["Paquete","oct-26 (informe Nº6)","nov-26 (informe Nº7)","dic-26 (previsto)","Estado físico declarado en el informe Nº7"]
for j,h in enumerate(SH): cell(vw,r,1+j,h,HEAD,"FFFFFF",True,9,True,True)
vw.row_dimensions[r].height=26; r+=1
for (pk,prev,nov,dic,est) in AVANCE_SALAS:
    bajo = int(nov.rstrip('%'))<50
    cell(vw,r,1,pk,None,"000000",False,9,False,True)
    cell(vw,r,2,prev,None,"555555",False,9,True)
    cell(vw,r,3,nov,("C62828" if bajo else "1565C0"),"FFFFFF",True,9.5,True)
    cell(vw,r,4,dic,None,"555555",False,9,True)
    cell(vw,r,5,est,None,"000000",False,8.5,False,True)
    vw.merge_cells(start_row=r,start_column=5,end_row=r,end_column=7)
    vw.row_dimensions[r].height=max(16,13*(1+len(est)//62)); r+=1
cell(vw,r,1,"La columna de noviembre es la que el informe Nº7 rotula «Previsto» para el mes informado: ABB no publica un «Actual» del mes en curso. La fila TOTAL GLOBAL de la columna del mes previo figura en 0% en las nueve tablas de origen, como en el informe anterior: es un artefacto de la planilla de ABB. En cambio el defecto de los pesos de la tabla de MT quedó CORREGIDO en este informe (ahora suman 100%).",
     None,"555555",False,8.5,False,True); vw.merge_cells(start_row=r,start_column=1,end_row=r,end_column=7); r+=2

cell(vw,r,1,"2 · ABB PMS — avance físico ponderado por especialidad (informe Nº 6, 30-11-2026)",None,NAVY,True,11); r+=1
AH=["Especialidad","Peso","oct-26 real","nov-26 previsto","nov-26 REAL","dic-26 previsto","dic-26 pronóstico"]
for j,h in enumerate(AH): cell(vw,r,1+j,h,HEAD,"FFFFFF",True,9,True,True)
vw.row_dimensions[r].height=28; r+=1
for (esp,peso,a,pv,re,op,opr) in AVANCE_PMS:
    tot = esp.startswith("TOTAL")
    fill = "1F3864" if tot else None; col="FFFFFF" if tot else "000000"
    cell(vw,r,1,esp,fill,col,tot,9); cell(vw,r,2,peso,fill,col,tot,9,True)
    cell(vw,r,3,a,fill,col,tot,9,True); cell(vw,r,4,pv,fill,col,tot,9,True)
    # el real de septiembre se resalta: verde si supera el previsto, rojo si no llega
    try: mejor = int(re.rstrip('%'))>=int(pv.rstrip('%'))
    except Exception: mejor=True
    cell(vw,r,5,re,("2E7D32" if mejor else "C62828"),"FFFFFF",True,9,True)
    cell(vw,r,6,op,fill,col,tot,9,True); cell(vw,r,7,opr,fill,col,tot,9,True)
    r+=1
r+=1
cell(vw,r,1,"Avance real de noviembre 62% contra 59% previsto: TRES PUNTOS POR ENCIMA DEL PLAN. La Fabricación arrancó al 25% y la Configuración al 25% cuando se preveía 0%. El reparo es cualitativo: la única actividad física que el informe declara en Fabricación es la platina de la maqueta del 16-12, y el pronóstico del propio ABB para diciembre es 75%, no 100%, con el fin de armado comprometido para el 17-12. Ver PA-18.",
     "FFF3E0","C62828",True,9.5,False,True); vw.merge_cells(start_row=r,start_column=1,end_row=r,end_column=7); r+=2

cell(vw,r,1,"3 · Avance declarado por provisión",None,NAVY,True,11); r+=1
PH=["Provisión","Fuente y fecha","Avance declarado","Observaciones"]
for j,h in enumerate(PH): cell(vw,r,1+j,h,HEAD,"FFFFFF",True,9,True,True)
vw.row_dimensions[r].height=26; r+=1
for (nm,fte,av,obs) in AVANCE_PROV:
    cell(vw,r,1,nm,None,"000000",True,9,False,True)
    cell(vw,r,2,fte,None,"555555",False,8.5,False,True)
    cell(vw,r,3,av,("90A4AE" if av in ("0%","sin dato","parcial") else "1565C0"),"FFFFFF",True,9.5,True)
    cell(vw,r,4,obs,None,"000000",False,8.5,False,True)
    vw.merge_cells(start_row=r,start_column=4,end_row=r,end_column=7)
    vw.row_dimensions[r].height=max(16,13*(1+len(obs)//78)); r+=1
r+=1
cell(vw,r,1,"4 · Previsión de fechas, lugares y RESULTADO de las FAT — ABB Salas (informe Nº 7), PMS (informe Nº 6) y CAT Miron",None,NAVY,True,11); r+=1
FH=["Equipo","Origen","Inicio FAT","Fin FAT","Lugar y RESULTADO"]
for j,h in enumerate(FH): cell(vw,r,1+j,h,HEAD,"FFFFFF",True,9,True,True)
r+=1
for (eq,org,ini,fin,lug) in FAT_PREV:
    cell(vw,r,1,eq,None,"000000",True,9,False,True); cell(vw,r,2,org,None,"555555",False,9,True)
    cell(vw,r,3,ini,None,"1F3864",True,9,True); cell(vw,r,4,fin,None,"1F3864",True,9,True)
    cell(vw,r,5,lug,None,"000000",False,9,False,True); vw.merge_cells(start_row=r,start_column=5,end_row=r,end_column=7)
    r+=1
cell(vw,r,1,"Son los eventos de witness de AESA (y de PPSA donde corresponda): dos viajes a Sorocaba (Brasil), uno a Santa Fe, uno a AMBA y dos a Mendoza. Conviene reservar agenda y pasajes con anticipación.",
     "FFF9C4","B8860B",True,9,False,True); vw.merge_cells(start_row=r,start_column=1,end_row=r,end_column=7); r+=2

cell(vw,r,1,"5 · Órdenes de compra de ABB a subproveedores (informe Nº 5)",None,NAVY,True,11); r+=1
PH2=["Doc. de compra","Descripción","Emisión","Proveedor","Origen","Entrega en origen"]
for j,h in enumerate(PH2): cell(vw,r,1+j,h,HEAD,"FFFFFF",True,9,True,True)
r+=1
for (doc,desc,em,prov,org,ent) in SUBPROV:
    tbd = "tbd" in ent
    cell(vw,r,1,doc,None,"000000",False,9,True); cell(vw,r,2,desc,None,"000000",True,9,False,True)
    cell(vw,r,3,em,None,"555555",False,9,True); cell(vw,r,4,prov,None,"000000",False,9,True)
    cell(vw,r,5,org,None,"555555",False,9,True)
    cell(vw,r,6,ent,("C62828" if tbd else None),("FFFFFF" if tbd else "1F3864"),True,9,True)
    r+=1
r+=1
cell(vw,r,1,"6 · Informe de avance ABB SALAS — síntesis del período",None,NAVY,True,11); r+=1
for (tit,txt) in SALAS_TXT:
    cell(vw,r,1,tit,"ECEFF1","333333",True,9,False,True)
    cell(vw,r,2,txt,None,"000000",False,8.5,False,True)
    vw.merge_cells(start_row=r,start_column=2,end_row=r,end_column=7)
    vw.row_dimensions[r].height=max(16,12*(1+len(txt)//118)); r+=1
r+=1
cell(vw,r,1,"7 · INAUCO — informe de avance Nº 1 (21-12-2026), el primero de toda la gestión",None,NAVY,True,11); r+=1
for (tit,txt) in INAUCO_TXT:
    cell(vw,r,1,tit,"E3F2FD","333333",True,9,False,True)
    cell(vw,r,2,txt,None,"000000",False,8.5,False,True)
    vw.merge_cells(start_row=r,start_column=2,end_row=r,end_column=7)
    vw.row_dimensions[r].height=max(16,12*(1+len(txt)//118)); r+=1
r+=1
cell(vw,r,1,"8 · HARG (HIMA Argentina) — reuniones de lanzamiento y alcance de la OC 4900123904",None,NAVY,True,11); r+=1
for (tit,txt) in HARG_TXT:
    cell(vw,r,1,tit,"E0F2F1","333333",True,9,False,True)
    cell(vw,r,2,txt,None,"000000",False,8.5,False,True)
    vw.merge_cells(start_row=r,start_column=2,end_row=r,end_column=7)
    vw.row_dimensions[r].height=max(16,12*(1+len(txt)//118)); r+=1
r+=1
cell(vw,r,1,"9 · CAT Miron — acta de inspección Nº 1 (21-10-2026)",None,NAVY,True,11); r+=1
for (tit,txt) in CAT_TXT:
    cell(vw,r,1,tit,"ECEFF1","333333",True,9,False,True)
    cell(vw,r,2,txt,None,"000000",False,8.5,False,True)
    vw.merge_cells(start_row=r,start_column=2,end_row=r,end_column=7)
    vw.row_dimensions[r].height=max(16,12*(1+len(txt)//118)); r+=1
r+=1
cell(vw,r,1,"10 · Informe de avance HPH (HIMA Alemania) — síntesis del período",None,NAVY,True,11); r+=1
for (tit,txt) in HPH_TXT:
    cell(vw,r,1,tit,"ECEFF1","333333",True,9,False,True)
    cell(vw,r,2,txt,None,"000000",False,8.5,False,True)
    vw.merge_cells(start_row=r,start_column=2,end_row=r,end_column=7)
    vw.row_dimensions[r].height=max(16,12*(1+len(txt)//118)); r+=1
r+=1
cell(vw,r,1,"11 · Informe de avance ABB PMS — síntesis del período",None,NAVY,True,11); r+=1
for (tit,txt) in AVANCE_TXT:
    cell(vw,r,1,tit,"ECEFF1","333333",True,9,False,True)
    cell(vw,r,2,txt,None,"000000",False,8.5,False,True)
    vw.merge_cells(start_row=r,start_column=2,end_row=r,end_column=7)
    vw.row_dimensions[r].height=max(16,12*(1+len(txt)//118)); r+=1
for c,w in zip("ABCDEFG",[34,17,15,17,15,17,17]): vw.column_dimensions[c].width=w

# ---------------- Hoja 5: Acopio de Materiales ----------------
aw=wb.create_sheet("Acopio de Materiales")
aw.merge_cells("A1:I1"); cell(aw,1,1,f"ACOPIO DE MATERIALES — seguimiento consolidado  ·  {REV} · {FECHA}",NAVY,"FFFFFF",True,12,True); aw.row_dimensions[1].height=22
aw.merge_cells("A2:I2"); cell(aw,2,1,"Detalle de los paquetes de acopio por provisión. El grado de avance del acopio es el mejor indicador temprano de cumplimiento de la entrega.",None,"555555",False,9)
AH=["Proveedor","Provisión","Paquete de acopio","Inicio","Fin","Crítico","Estado (plan)","% acopiado (real)","Observaciones"]
for j,h in enumerate(AH): cell(aw,4,1+j,h,HEAD,"FFFFFF",True,9,True,True)
aw.row_dimensions[4].height=28
r=5
for (name,ven,col,ms) in PROV:
    for (cod,hito,ini,fin,crit,obs,acop) in ms:
        if not acop: continue
        est=estado(ini,fin)
        cell(aw,r,1,ven,col,"FFFFFF",True,9,True)
        cell(aw,r,2,name,None,"000000",False,8.5,False,True)
        paq=hito[len("ACOPIO — "):] if hito.startswith("ACOPIO — ") else hito
        cell(aw,r,3,paq,None,"000000",crit==1,9,False,True)
        cell(aw,r,4,ini.strftime("%d/%m/%Y"),None,"1F3864",False,8.5,True)
        cell(aw,r,5,fin.strftime("%d/%m/%Y"),None,"1F3864",crit==1,8.5,True)
        cell(aw,r,6,"SÍ" if crit else "",("C62828" if crit else None),"FFFFFF" if crit else "000000",True,8.5,True)
        cell(aw,r,7,est,EST_FILL[est],"FFFFFF",True,8.5,True)
        cell(aw,r,8,"",None,"000000",False,9,True)
        cell(aw,r,9,obs,None,"555555",False,8.5,False,True)
        r+=1
for c,w in zip("ABCDEFGHI",[9,44,46,12,12,8,16,15,34]): aw.column_dimensions[c].width=w
aw.freeze_panes="A5"
r+=1
cell(aw,r,1,"Nota: 'Fin' del paquete = fecha planificada de acopio completo en fábrica. La columna '% acopiado (real)' se completa en cada reporte de seguimiento.",None,"555555",False,9)

# ---------------- Hoja 6: Timeline ----------------
tw=wb.create_sheet("Timeline (Gantt hitos)")
tw.merge_cells(start_row=1,start_column=1,end_row=1,end_column=3+len(MESES))
cell(tw,1,1,f"TIMELINE DE HITOS EJECUTIVOS  ·  {REV} · {FECHA}  ·  corte: entrega de equipos  ·  ◆ = camino crítico",NAVY,"FFFFFF",True,12,True); tw.row_dimensions[1].height=22
r=3
cell(tw,r,1,"Provisión / Hito",HEAD,"FFFFFF",True,8.5,False,True); cell(tw,r,2,"Inicio",HEAD,"FFFFFF",True,8.5,True); cell(tw,r,3,"Fin",HEAD,"FFFFFF",True,8.5,True)
for j,(y,m) in enumerate(MESES):
    cell(tw,r,4+j,f"{M3[m]}-{str(y)[2:]}",HEAD,"FFFFFF",True,7.5,True,True)
    tw.column_dimensions[get_column_letter(4+j)].width=6.5
tw.row_dimensions[r].height=26; r+=1
def midx(d):
    for j,(y,m) in enumerate(MESES):
        if d.year==y and d.month==m: return j
    return None
for (name,ven,col,ms) in PROV:
    tw.merge_cells(start_row=r,start_column=1,end_row=r,end_column=3+len(MESES))
    cell(tw,r,1,f"▶  {name}",col,"FFFFFF",True,9.5); tw.row_dimensions[r].height=16; r+=1
    for (cod,hito,ini,fin,crit,obs,acop) in ms:
        cp=(name,hito) in CP_MARK
        base = CPFILL if cp else ("FFF3E0" if acop else None)
        cell(tw,r,1,f"{cod} · "+("◆ " if cp else "")+hito,base,"000000",crit==1,8.3,False,True)
        cell(tw,r,2,ini.strftime("%d/%m/%y"),None,"1F3864",False,8,True)
        cell(tw,r,3,fin.strftime("%d/%m/%y"),None,"1F3864",crit==1,8,True)
        a,b=midx(ini),midx(fin)
        for j in range(len(MESES)):
            v=""; f=None
            if a is not None and b is not None and a<=j<=b:
                f = "C62828" if crit else col
                if a==b or j==b: v="◆" if crit else "■"
            cell(tw,r,4+j,v,f,"FFFFFF",True,8,True)
        r+=1
    r+=1
for c,w in zip("ABC",[62,10,10]): tw.column_dimensions[c].width=w
tw.freeze_panes="D4"

# ---------------- Hoja 7: Notas ----------------
nw=wb.create_sheet("Notas y criterios")
cell(nw,1,1,"NOTAS Y CRITERIOS",NAVY,"FFFFFF",True,12)
for i,n in enumerate(NOTAS):
    cell(nw,3+i,1,"• "+n,None,("C62828" if n.startswith("ALERTA") else "000000"),n.startswith("ALERTA"),9,False,True)
    nw.row_dimensions[3+i].height=32
nw.column_dimensions['A'].width=165

out=os.path.join(GEN,f"Cronograma Ejecutivo Provisiones Criticas - {REV} - {FECHA}.xlsx")
wb.save(out)
print("OK ->",out)
for (name,ven,col,ms) in PROV:
    cum=sum(1 for m in ms if estado(m[2],m[3])=="Cumplido s/plan")
    ac=sum(1 for m in ms if m[6]); cp=sum(1 for m in ms if (name,m[1]) in CP_MARK)
    print(f"  {name[:50]:50} hitos={len(ms):2} acopio={ac} CC={cp:2} cumpl={cum:2} entrega={entrega_de(name,ms).strftime('%d/%m/%Y')}")
# control: todas las claves de CP_MARK y PA_MARK deben existir
todos={(n,m[1]) for (n,v,c,ms) in PROV for m in ms}
falt=[k for k in list(CP_MARK)+list(PA_MARK) if k not in todos]
print("claves sin correspondencia:",falt if falt else "ninguna")
