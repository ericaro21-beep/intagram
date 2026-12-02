# -*- coding: utf-8 -*-
"""Preguntas TAA, ejercicios prácticos y control de cobertura que faltaban en la guía."""

ELAB = '<span class="elab">resolución elaborada</span>'

# ---------------------------------------------------------------- TAA Teoría
TAAT = """
<h2 id="taa-add" class="tu">Agregadas en la revisión del Drive (dic. 2026)</h2>
<p class="corto">Preguntas que aparecen en los PDF del Drive y que todavía no estaban en la guía. Cada una indica unidad y fuente. Las que no traían respuesta tienen la marca <span class="elab">resolución elaborada</span>.</p>

<div class="qa" id="add-actuador"><div class="q"><span class="tag">TAA · U10 Válvulas</span>Un actuador es un: a. Componente que posiciona otro componente · b. Cuerpo de una válvula · c. Símbolo de línea · d. Elemento final de control</div>
<div class="ans"><b>a. Componente que posiciona otro componente</b> (el actuador mueve el obturador; la válvula completa es el elemento final de control). <span class="src">Fuente: TAA Instru (2).pdf (Drive · TAAs), cuestionario tipo eAula.</span></div></div>

<div class="qa" id="add-decide"><div class="q"><span class="tag">TEO 2P · U5 Modos</span>El componente que toma las decisiones que afectan las variables en un proceso de control es el: a. Transmisor · b. Sensor · c. Controlador · d. Elemento final de control</div>
<div class="ans"><b>c. Controlador</b>. <span class="src">Fuente: TEO 2P_fullMC (2).pdf (Mariela Candia).</span></div></div>

<div class="qa" id="add-respuesta"><div class="q"><span class="tag">TEO 2P · U5 Modos</span>¿Cuál tipo de acción de control esperaría usted que produzca esta respuesta? a. On/Off · b. Proporcional · c. PI <i>(con gráfico)</i></div>
<div class="ans">El PDF no conserva el gráfico ni la respuesta marcada. Para reconocerla: <b>oscilación sostenida</b> alrededor del set point → <b>On/Off</b>; se estabiliza pero <b>queda separada</b> del set point (offset) → <b>Proporcional</b>; se estabiliza <b>sobre</b> el set point → <b>PI</b>. Mismo criterio que la preg. 42 del final (A insuficiente, B PI, C excesiva). """ + ELAB + """ <span class="src">Fuente: TEO 2P_fullMC (2).pdf.</span></div></div>

<div class="qa" id="add-2p-sensores"><div class="q"><span class="tag">TAA 2P · U8 · U9</span>Principio de funcionamiento de un sensor de temperatura, termopar y caudalímetro magnético.</div>
<div class="ans"><b>Sensor de temperatura por termorresistencia (Pt-100):</b> la resistencia del metal (platino, cobre, níquel) varía con la temperatura. <b>Termopar:</b> dos metales distintos unidos en la junta caliente; la diferencia de temperatura con la junta fría genera una f.e.m. (efecto Seebeck) proporcional, que se indica, registra o transmite. <b>Caudalímetro magnético:</b> ley de Faraday; el fluido conductor que atraviesa el campo magnético induce un voltaje proporcional a su velocidad, medido por electrodos (= caudal volumétrico). Desarrollo completo en las preguntas 63, 70 y 73 del final. <span class="src">Fuente: TAAS INSTRU.pdf (Drive · TAAs), anotación «2p».</span></div></div>

<div class="qa" id="add-sucios"><div class="q"><span class="tag">TEO 2P · U9 Caudal</span>F o V: «tal caudalímetro se puede usar para fluidos sucios» (el profe cambia el medidor).</div>
<div class="ans">Regla para decidir: <b>con partes móviles mojadas</b> (desplazamiento positivo, turbina, área variable) → solo fluidos <b>limpios</b> (F). <b>Sin partes móviles mojadas</b> (vórtice, presión diferencial, target, térmico) → toleran algo, pero los fluidos excesivamente sucios tapan tubos de impulsión (en general F). <b>Libres de obstrucción</b> (Coriolis, magnético, ultrasónico) → mantienen el desempeño con fluidos <b>sucios y abrasivos</b> (V). <b>Sensores externos</b> (pinza ultrasónica, vertedero) → no tocan el fluido. <span class="src">Fuente: TEO 2P_fullMC (2).pdf; Estebanario Teoría 2P, cap. 9.</span></div></div>

<div class="qa" id="add-cascada-lento"><div class="q"><span class="tag">Clase · U2 Control</span>En un control en cascada, ¿qué lazo y qué controlador deben ser los más lentos? ¿Cuál debe tener la ganancia más alta? ¿Qué relación de constantes de tiempo se recomienda?</div>
<div class="ans">El <b>lazo mayor (exterior)</b> es el más lento, y su controlador también: es el <b>maestro</b>, con set point <b>local</b>. El <b>lazo menor</b> contiene la variable más rápida; su controlador (<b>esclavo</b>, set point <b>remoto</b>) se sintoniza con la <b>ganancia más alta posible</b>. <b>T<sub>M</sub>/T<sub>E</sub> ≥ 5</b>. """ + ELAB + """ <span class="src">Fuente: Clase 3_Teo_Control Realimentado (marcado «TEMA DE EXAMEN»).</span></div></div>

<div class="qa" id="add-velocidad"><div class="q"><span class="tag">Clase · U2 Control</span>¿Qué procesos son los más lentos y cuáles los más rápidos?</div>
<div class="ans">Más <b>lentos</b>: los que dependen de la <b>temperatura</b>. Más <b>rápidos</b>: los que dependen del <b>caudal</b>. Por eso, en una cascada temperatura-caudal, el maestro es el de temperatura y el esclavo el de caudal. <span class="src">Fuente: Clase 3_Teo_Control Realimentado.</span></div></div>

<div class="qa" id="add-contra"><div class="q"><span class="tag">Control de fuentes</span>Respuestas del Drive que contradicen la guía o a otra fuente</div>
<div class="ans"><ul>
<li><b>Final 40</b>: el PDF «Precisas Final» dice «BP = 400 % y G = 0,25». <b>Correcto: G = 4, BP = 25 %</b> (TEO 2P y fórmula).</li>
<li><b>Final 41</b>: el PDF dice «Salida = 120 %». <b>Correcto: 80 %</b> (60 % + 2 × 10 %).</li>
<li><b>Final 55 g / 68 h</b> (burbujeador): «Precisas Final» = F; TEO 2P = V. La guía sigue el gabarito (F).</li>
<li><b>Final 55 e</b>: el TEO 2P aclara que los básicos son T, J, E, K («Y» en el apunte) y los nobles S, R, B → F.</li>
<li><b>Precisión</b>: el apunte de clase la define como consistencia; el banco del final, como cercanía al valor real (ver Desarrollo de la Unidad 1).</li>
</ul></div></div>
"""

# ---------------------------------------------------------------- TAA Práctica
TAAP = """
<h2 id="taap-add" class="tu">Neumática del Drive que faltaba (TAA Instru · TAAS INSTRU)</h2>
<p class="corto">Enunciados originales de los TAA del 1P (FluidSIM, 2021) que no estaban en la guía. Las soluciones las armé yo a partir del enunciado (marca <span class="elab">resolución elaborada</span>): los archivos del Drive solo tienen capturas del FluidSIM y la imagen no se puede leer como texto.</p>

<div class="qa tarea" id="add-cubo"><div class="q"><span class="tag">TAA 1P · Ejercicio 1 · cubo</span>1- Para realizar una parte del proceso de fabricación de un cubo se dispone de dos cilindros neumáticos. El cilindro 1A1 debe trasladar el cubo pre-fabricado del punto A a B una vez que el rodillo S1 detecta la presencia del cubo; para que posterior a esto se proceda a una perforación por golpe, que se lleva a cabo gracias al cilindro 1A2. Este último procedimiento comienza con el accionamiento del rodillo S2. Los rodillos S3 y S4 se encargan de conmutar la válvula neumática que acciona el cilindro 1A2. a) Realizar el diagrama neumático para realizar el proceso (5 pts). b) Identificar y explicar el principio de funcionamiento de los componentes (5 pts).</div>
<div class="ans">""" + ELAB + """
<p><b>Componentes:</b> compresor (0.0) y unidad FRL (0.1); dos cilindros de <b>doble efecto</b> (1A1 traslado, 1A2 perforación); dos válvulas <b>5/2 biestables de pilotaje neumático</b> (1V1 para 1A1, 2V1 para 1A2); válvulas <b>3/2 NC con rodillo</b> S1 (presencia del cubo), S2 (1A1 en B), S3 y S4 (finales de carrera de 1A2); estranguladoras antirretorno para regular velocidad.</p>
<p><b>Secuencia:</b> 1A1+ · 1A2+ · 1A2− · 1A1− (A+ B+ B− A−).</p>
<ol>
<li><b>S1</b> detecta el cubo → su salida 2 pilota la entrada <b>14</b> de 1V1 → P→4 → <b>1A1 avanza</b> y lleva el cubo de A a B.</li>
<li>Al llegar a B, 1A1 pisa <b>S2</b> → pilota la <b>14</b> de 2V1 → <b>1A2 avanza</b> y perfora.</li>
<li>Al final de su carrera, 1A2 pisa <b>S3</b> → pilota la <b>12</b> de 2V1 → <b>1A2 retrocede</b>.</li>
<li>Al volver, 1A2 pisa <b>S4</b> → pilota la <b>12</b> de 1V1 → <b>1A1 retrocede</b> a A y queda listo para el siguiente cubo.</li>
</ol>
<p><b>Ojo (superposición de señales):</b> en A+ B+ B− A−, S4 está pisado en reposo (1A2 retraído) y S2 sigue pisado cuando S3 pide el retroceso de 1A2: alguna 5/2 tendría <b>las dos señales a la vez</b> y no conmutaría. Hay dos soluciones: (1) usar <b>rodillos escamoteables</b> (actúan en un solo sentido) para S2 y S4, que dan solo un pulso; (2) un mando en <b>cascada de 2 grupos</b> (grupo I: A+ B+; grupo II: B− A−) con una 5/2 de memoria extra que alimenta un grupo por vez.</p>
<p><b>Interpretación:</b> el enunciado dice que S3 y S4 conmutan la válvula de 1A2. Si el profesor lo pide así, S3 (1A2 adelante) manda el retroceso de 1A2 y S4 (1A2 atrás) confirma el fin; aclará en el examen que el retorno de 1A1 lo inicia S4.</p>
<p><b>Principio de los componentes:</b> la 5/2 biestable <b>memoriza</b> la última señal de pilotaje (14 = avance, 12 = retroceso); la 3/2 NC con rodillo deja pasar aire (1→2) solo mientras está pisada; el cilindro de doble efecto avanza y retrocede con aire; la estranguladora antirretorno frena el escape para controlar la velocidad.</p>
<p class="src">Fuente: TAA Instru (2).pdf y TAAS INSTRU.pdf (Drive · TAAs), clase del 29/03/2021 en FluidSIM.</p></div></div>

<div class="qa tarea" id="add-apilados"><div class="q"><span class="tag">TAA 1P · Ejercicio 2 · paquetes apilados</span>2- En un proceso de fabricación, se tienen apilonados paquetes como muestra en la figura. El avance del cilindro 1A1 está dado por un pulsador y el retroceso por un rodillo que actúa como final de carrera. Una vez que el cilindro 1A1 haya completado la carrera, el cilindro 1A2 avanza ubicando los paquetes en cajas; su retorno depende de otro rodillo. Para medida de seguridad el sistema dispone de un pulsador con enclavamiento que bloquea todo el circuito. a) Realizar el diagrama neumático para realizar el proceso. b) Identificar y explicar el principio de funcionamiento de los componentes.</div>
<div class="ans">
<p><b>Componentes (según la descripción del alumno en el TAA):</b> compresor <b>0.0</b>; válvula <b>1.1</b> 3/2 NC con <b>pulsador con enclavamiento</b> (al accionarla queda fija y alimenta todo el circuito; al soltarla corta el aire de todas las válvulas de señal = parada de seguridad); válvula <b>1.2</b> 3/2 NC con <b>pulsador manual</b> y retorno por resorte; válvula <b>1.5</b> 5/2 con <b>pilotaje y retorno neumáticos</b> (biestable) para 1A1; válvula <b>1.3</b> 3/2 con <b>rodillo</b> y retorno por resorte (final de carrera S1 de 1A1); para 1A2, otra 5/2 biestable (2.1) y su rodillo de final de carrera.</p>
<ol>
<li>Con 1.1 enclavada hay aire en el circuito. Al pulsar <b>1.2</b>, el aire pasa 1→2 y pilota <b>1.5</b>, que cambia de posición: el aire llega a la cámara trasera de <b>1A1</b>, que <b>avanza</b>.</li>
<li>Al completar la carrera, 1A1 pisa el rodillo <b>1.3 (S1)</b>: su señal pilota el retorno de 1.5 (<b>1A1 retrocede</b>) y, en paralelo, el avance de la 5/2 de 1A2 (<b>1A2 avanza</b> y ubica los paquetes en cajas).</li>
<li>Al final de su carrera, 1A2 pisa su rodillo → pilota el retorno de su 5/2 → <b>1A2 retrocede</b>.</li>
<li>Si se desenclava 1.1, no llega aire a las válvulas de señal y todo el circuito queda bloqueado.</li>
</ol>
<p><b>Ojo:</b> si el operario mantiene pulsado 1.2 cuando 1A1 ya pisó S1, la 1.5 recibe las dos señales y no retrocede. Hay que soltar el pulsador antes o usar un rodillo escamoteable.</p>
""" + ELAB + """ <span class="src">Fuente: TAA Instru (2).pdf (Drive · TAAs), «Ejercicio 2» redactado por un alumno.</span></div></div>

<div class="qa tarea" id="add-cajas"><div class="q"><span class="tag">TAA 1P · Ejercicio 2 b · cajas a la cinta superior</span>b) En un proceso de fabricación, se desea ubicar las cajas elaboradas, y en este procedimiento actúan dos cilindros neumáticos como muestra en la figura. El avance del cilindro 1A1 está dado por un rodillo que siente la presencia de la caja y el retroceso por un rodillo que actúa como final de carrera. Una vez que el cilindro 1A1 haya completado la carrera, el cilindro 1A2 avanza ubicando los paquetes en la cinta transportadora superior; su retorno depende de otro rodillo. b.1) Realizar el circuito neumático del proceso (4 pts).</div>
<div class="ans">""" + ELAB + """
<p>Es el ejercicio anterior con un <b>rodillo de presencia</b> en lugar del pulsador:</p>
<ol>
<li>La caja pisa el rodillo <b>S0</b> (3/2 NC) → pilota la <b>14</b> de la 5/2 de 1A1 → <b>1A1 avanza</b> (eleva la caja).</li>
<li>Al final de carrera de 1A1, el rodillo <b>1S2</b> pilota la <b>12</b> de su 5/2 (<b>1A1 retrocede</b>) y la <b>14</b> de la 5/2 de 1A2 (<b>1A2 avanza</b> y empuja la caja a la cinta superior).</li>
<li>El rodillo <b>2S2</b> (1A2 adelante) pilota la <b>12</b> de la 5/2 de 1A2 → <b>1A2 retrocede</b>.</li>
</ol>
<p>Si la caja sigue pisando S0 cuando llega la orden de retroceso, hay superposición de señales: S0 tiene que liberarse al subir la caja, o usar un rodillo escamoteable.</p>
<span class="src">Fuente: TAA Instru (2).pdf (Drive · TAAs).</span></div></div>

<div class="qa tarea" id="add-ej3"><div class="q"><span class="tag">TAA 1P · Ejercicio 3 · completar la descripción</span>Ejercicio 3 (descripción de un alumno con espacios para completar): «El Compresor (0.0) alimenta el sistema, que posteriormente presenta un sistema de (0.1) que (inserte nombre)………… La válvula (1.1) de 3 vías y 2 posiciones, de acción manual por botón y retroceso por resorte, se encuentra normalmente cerrada… La válvula (1.2) de 5 vías y 2 posiciones, de acción neumática y retroceso neumático… El cilindro de doble efecto (1A1) se extiende hasta ser detectado por el sensor (S1). La señal que emite el sensor (S1) se transmite hasta el accionador (inserte nombre) de la válvula (1.3). La válvula (1.3) de 3 vías y dos posiciones se encuentra normalmente cerrada.»</div>
<div class="ans">""" + ELAB + """
<ul>
<li>(0.1) = <b>unidad de mantenimiento FRL</b> (filtro, regulador con manómetro y lubricador).</li>
<li>Accionador de la 1.3 = <b>rodillo</b> (final de carrera mecánico) con retorno por resorte, o un <b>pilotaje neumático</b> si S1 es un sensor neumático de proximidad.</li>
<li>Funcionamiento: al pulsar 1.1, el aire pilota la 1.2 (5/2 biestable), que alimenta la cámara trasera de 1A1 → avance. Al llegar a S1 se acciona la 1.3, cuya salida pilota el otro lado de la 1.2 → <b>retroceso</b>. Es un ciclo único de ida y vuelta.</li>
</ul>
<span class="src">Fuente: TAA Instru (2).pdf (Drive · TAAs).</span></div></div>

<div class="qa tarea" id="add-clase2"><div class="q"><span class="tag">Clase 2 · ejercicios de repaso</span>(a) Mando de un cilindro de simple efecto: el vástago debe salir al accionar un pulsador y regresar al soltarlo. (b) Mando de un cilindro de doble efecto: el vástago debe salir o entrar según se accione una válvula. (c) Mando con selector de circuito: el vástago debe poderse hacer salir desde dos puntos diferentes. (d) Regulación de la velocidad de salida en un cilindro de simple efecto.</div>
<div class="ans">
<ol type="a">
<li><b>Válvula 3/2 NC</b> con pulsador y retorno por muelle. Al accionar: P→A (R cerrado) → sale. Al soltar: el muelle de la válvula pone A→R y cierra P → el muelle del cilindro lo hace entrar.</li>
<li><b>Válvula 4/2 o 5/2</b> (un doble efecto necesita 4 o 5 vías). En reposo P→B y A→R: vástago retraído. Al accionar: P→A y B→R → sale; al soltar vuelve. En la 5/2 los escapes son R y S. Con estranguladoras se regula la velocidad; con un botón con enclavamiento el operario tiene las manos libres.</li>
<li>Dos <b>3/2</b> (1.2 y 1.4) a un <b>selector de circuito (O)</b>: al accionar cualquiera, el aire va de X (o Y) hacia A y al cilindro. Sin el selector, el aire escaparía por la 3/2 no accionada.</li>
<li>En simple efecto la velocidad solo se puede reducir <b>estrangulando el aire de alimentación</b> (estranguladora antirretorno en la entrada). Se usan reguladores para que el accionamiento sea suave y controlable.</li>
</ol>
<span class="src">Fuente: Clase 2_Teo_Neumática continuación (Drive · Estebanarios).</span></div></div>
"""

# ---------------------------------------------------------------- Cobertura (Repaso)
COBERTURA = """
<h2 id="cobertura">Control de cobertura y fuentes</h2>
<p class="corto">Registro de la revisión del 2/12/2026: qué se revisó, qué se incorporó y qué falta. Regla del proyecto: <b>exhaustividad antes que síntesis</b>; no se borró nada de la guía anterior.</p>
<table class="dt cov"><tr><th>Fuente</th><th>Ubicación</th><th>Estado</th><th>Dónde quedó</th></tr>
<tr><td>Clase 1_Teo_Introducción y Neumática</td><td>Drive · Estebanarios › 9no › Instrumentación › Clases › Teoría</td><td class="ok">Leída e incorporada</td><td>Desarrollo U1 y U11</td></tr>
<tr><td>Clase 2_Teo_Neumática continuación</td><td>ídem</td><td class="ok">Leída e incorporada</td><td>Desarrollo U11 · TAA Práctica «Clase 2»</td></tr>
<tr><td>Clase 3_Teo_Control Realimentado</td><td>ídem</td><td class="ok">Leída e incorporada</td><td>Desarrollo U1, U2 · TAA Teoría agregadas</td></tr>
<tr><td>Clase 4_Teo_Diagramas de instrumentación</td><td>ídem</td><td class="ok">Leída e incorporada</td><td>Desarrollo U3</td></tr>
<tr><td>Clase 6_Teo_Medición de temperatura</td><td>ídem</td><td class="ok">Leída e incorporada</td><td>Desarrollo U8</td></tr>
<tr><td>Estebanario Teoría 2P Instru.pdf (cap. 5 a 10)</td><td>Drive · Dijke › Instru › Resumen</td><td class="ok">Leído e incorporado (el texto del cap. 10 llega hasta «Internos»)</td><td>Desarrollo U5 a U10</td></tr>
<tr><td>EXAMEN FINAL … .pdf y (1).pdf · «Precisas Final» 82 preg.</td><td>Drive · Estebanarios › TAAs</td><td class="ok">Comparadas pregunta por pregunta: las 82 ya estaban</td><td>TAA Teoría · contradicciones en «Agregadas»</td></tr>
<tr><td>TEO 2P_fullMC (2).pdf (Mariela Candia)</td><td>Drive · TAAs</td><td class="ok">Leído; faltantes agregados</td><td>TAA Teoría «Agregadas» · Desarrollo U5, U7</td></tr>
<tr><td>TAA Instru (2).pdf</td><td>Drive · TAAs</td><td class="ok">Leído; faltantes agregados</td><td>TAA Práctica «Neumática del Drive que faltaba» · Desarrollo U2, U4</td></tr>
<tr><td>TAAS INSTRU.pdf (80 mil caracteres, OCR de manuscritos)</td><td>Drive · TAAs</td><td class="warn">Texto revisado; los manuscritos tienen OCR ilegible y las figuras no se extrajeron</td><td>Ejercicios 1–13 del 1P (los que faltaban, agregados) · pregunta 2P de PLC</td></tr>
<tr><td>Eje1.pdf · Eje02.pdf</td><td>Drive · TAAs</td><td class="ok">Ya estaban (TAA 1P Ejercicio 01 y Circuito 1)</td><td>TAA Práctica</td></tr>
<tr><td>Solución de problemas de neumática básica.pdf</td><td>Drive · TAAs</td><td class="ok">Ya estaba (20 problemas)</td><td>TAA Práctica</td></tr>
<tr><td>TP2_Medicion_de_Nivel_FINAL (pdf/docx/pptx)</td><td>Drive (tu carpeta del grupo)</td><td class="ok">PDF leído e incorporado</td><td>Desarrollo U7</td></tr>
<tr><td>WhatsApp Image 2025-09-12 (1er Examen Final 26/11/2024, compactadora)</td><td>Drive · TAAs</td><td class="ok">Leída (OCR): ya estaba resuelta</td><td>TAA Práctica › Exámenes finales</td></tr>
<tr><td>TEMA 1 «Ambos retroceden» (archivo de FluidSIM)</td><td>Drive · Exámenes práctica › 1er Parcial</td><td class="warn">Archivo de simulador: no se puede leer como texto</td><td>Pendiente: abrir en FluidSIM</td></tr>
<tr><td>Instrumentacion y automatizacion.nsa (Notability)</td><td>Drive · tus notas</td><td class="warn">Formato propietario (zip de Notability): no se pudo leer</td><td>Pendiente: exportar a PDF</td></tr>
<tr><td>Carpetas Dijke › Unidades, TAAS › 1 Parcial, Ejercicios › 1 Parcial; Industrial FIUNA › Instru; «Materiales del profe»</td><td>Drive</td><td class="warn">El buscador del Drive no devolvió archivos dentro (vacías o sin permiso de listado)</td><td>Pendiente: confirmar</td></tr>
<tr><td>Aula virtual FIUNA (curso 908)</td><td>eaula.ing.una.py</td><td class="no">Sin acceso (requiere iniciar sesión)</td><td>Pendiente</td></tr>
<tr><td>Learning Journey</td><td>—</td><td class="no">Sin acceso</td><td>Pendiente</td></tr></table>

<h3>Pendiente para completar la cobertura</h3>
<ol>
<li><b>Aula virtual y Learning Journey:</b> descargá las unidades, PDF, presentaciones y los cuestionarios (o capturas) a una carpeta del Drive para que los incorpore y marque en rojo las preguntas de los cuestionarios.</li>
<li><b>Imágenes de los TAA:</b> las figuras de TAAS INSTRU.pdf y TAA Instru (2).pdf (P&amp;ID, circuitos de FluidSIM) no se pudieron extraer como imagen en esta sesión. Si las necesitás embebidas, subí los PDF o las capturas sueltas.</li>
<li><b>Notas .nsa:</b> exportá «Instrumentacion y automatizacion.nsa» a PDF desde Notability.</li>
</ol>
"""
