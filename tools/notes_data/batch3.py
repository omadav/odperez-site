# Paper notes, batch 3: working papers and preprints.

NOTES = [
# ---------------------------------------------------------------------------
dict(
    slug_en='2026-12-paper-attentional-habits-choice', slug_es='2026-12-nota-habitos-atencionales-eleccion',
    match='Measuring behavioral and attentional habits in economic choice experiments',
    authors='Pérez, O. D., Henríquez-Jara, B., & Muñoz, S.', year=2026,
    title='Measuring behavioral and attentional habits in economic choice experiments',
    venue='SSRN working paper', doi='10.2139/ssrn.7315221',
    en=dict(
        title='Habits without rewards: repetition alone narrows choice and attention',
        desc='Paper note on Pérez, Henríquez-Jara & Muñoz (2026), SSRN. In a choice experiment with no feedback at all, repeated decisions in a stable display produced habitual choice and narrower visual attention.',
        cats=['Actions & Habits', 'Attention', 'Choice modeling'],
        sig='Attempts to create habits in humans by extended training have largely failed. We adapted the overtraining idea to a discrete-choice experiment with no outcomes and no feedback. With repetition, people increasingly repeated a previous choice even when its current value no longer predicted it, and their visual attention narrowed. Changing the layout of the screen reversed both. Repetition in a stable environment appears sufficient to produce habitual choice.',
        caption='Schematic of the design and main findings.',
        sections=[
            ('The question, in plain words', '''
Habits are actions that persist although their consequences are no longer valued, and they are thought to form when behavior is repeated in stable environments. Rodent studies show this transition with extended training, but in humans it has been hard to reproduce. Most of those studies also rely on rewards. We asked whether repetition alone, with no feedback at all, can produce habits in the kind of multiattribute choices that economists and transport researchers use to measure preferences.
'''),
            ('@diagram', ''),
            ('What we did', '''
114 adults made 150 choices among alternatives whose attributes changed from trial to trial, with no outcome and no feedback, while we recorded their eye movements. A choice model was trained to predict choices and to infer, trial by trial, the subjective value of each alternative for each person. Our test for habits was **inconsistency under devalued expected utility**: repeating a previously chosen alternative on trials where its current value no longer predicted that choice.
'''),
            ('What we found', '''
- With training, participants **increasingly repeated a previously chosen alternative** when its current value no longer supported it, while their **relative preferences stayed stable**.
- In parallel, **visual attention became narrower**, suggesting less exploration of information.
- **Disrupting the spatial stability of the display reversed both effects**, although habitual responding then began to accrue again at its earlier rate.
'''),
            ('Why this is important', '''
Repetition in a stable environment seems to be enough to produce habitual choice, even without rewards. This matters for anyone who estimates preferences from repeated choices: part of what looks like a preference may be a habit. It also shows that attention is both shaped by the stability of the environment and shapes how much current value controls choice. This work grew out of Sebastián Muñoz's M.Sc. thesis.
'''),
        ]),
    es=dict(
        title='Hábitos sin recompensas: la repetición por sí sola estrecha la elección y la atención',
        desc='Nota sobre Pérez, Henríquez-Jara y Muñoz (2026), SSRN. En un experimento de elección sin ninguna retroalimentación, las decisiones repetidas en una pantalla estable produjeron elección habitual y una atención visual más estrecha.',
        cats=['Acciones y hábitos', 'Atención', 'Modelos de elección'],
        sig='Los intentos de crear hábitos en humanos mediante entrenamiento extenso han fallado en gran medida. Adaptamos la idea del sobreentrenamiento a un experimento de elección discreta sin resultados ni retroalimentación. Con la repetición, las personas repetían cada vez más una elección previa aun cuando su valor actual ya no la predecía, y su atención visual se estrechó. Cambiar la disposición de la pantalla revirtió ambos efectos. La repetición en un entorno estable parece suficiente para producir elección habitual.',
        caption='Esquema del diseño y los hallazgos principales.',
        sections=[
            ('La pregunta, en simple', '''
Los hábitos son acciones que persisten aunque sus consecuencias ya no se valoren, y se piensa que se forman cuando la conducta se repite en entornos estables. Los estudios en roedores muestran esta transición con entrenamiento extenso, pero en humanos ha sido difícil de reproducir. La mayoría de esos estudios además depende de recompensas. Nos preguntamos si la repetición por sí sola, sin ninguna retroalimentación, puede producir hábitos en el tipo de elecciones multiatributo que economistas e investigadores de transporte usan para medir preferencias.
'''),
            ('@diagram', ''),
            ('Qué hicimos', '''
114 adultos hicieron 150 elecciones entre alternativas cuyos atributos cambiaban de un ensayo a otro, sin resultado ni retroalimentación, mientras registrábamos sus movimientos oculares. Se entrenó un modelo de elección para predecir las elecciones e inferir, ensayo a ensayo, el valor subjetivo de cada alternativa para cada persona. Nuestra prueba de hábitos fue la **inconsistencia bajo utilidad esperada devaluada**: repetir una alternativa elegida antes en ensayos en que su valor actual ya no predecía esa elección.
'''),
            ('Qué encontramos', '''
- Con el entrenamiento, los participantes **repetían cada vez más una alternativa elegida antes** cuando su valor actual ya no la respaldaba, mientras sus **preferencias relativas se mantenían estables**.
- En paralelo, **la atención visual se volvió más estrecha**, lo que sugiere menos exploración de información.
- **Alterar la estabilidad espacial de la pantalla revirtió ambos efectos**, aunque luego la respuesta habitual empezó a acumularse de nuevo a su ritmo anterior.
'''),
            ('Por qué es importante', '''
La repetición en un entorno estable parece bastar para producir elección habitual, incluso sin recompensas. Esto importa para quien estima preferencias a partir de elecciones repetidas: parte de lo que parece una preferencia puede ser un hábito. También muestra que la atención es moldeada por la estabilidad del entorno y, a la vez, moldea cuánto controla el valor actual la elección. Este trabajo nació de la tesis de magíster de Sebastián Muñoz.
'''),
        ]),
    diagram=dict(
        en=[dict(k='1 · Repeat', t='150 choices, no feedback', l='Alternatives vary in their attributes; eye movements are recorded.'),
            dict(k='2 · Model', t='Value inferred trial by trial', l='A choice model estimates what each person should prefer on each trial.'),
            dict(k='3 · Habit test', t='Repeating despite lower value', l='Habitual repetition grows and attention narrows with training.', tone='warm'),
            dict(k='4 · Disrupt', t='Change the screen layout', l='Both effects reverse, then habits start to build up again.', hl=True)],
        es=[dict(k='1 · Repetir', t='150 elecciones, sin retroalimentación', l='Las alternativas varían en sus atributos; se registran los movimientos oculares.'),
            dict(k='2 · Modelar', t='Valor inferido ensayo a ensayo', l='Un modelo de elección estima qué debería preferir cada persona en cada ensayo.'),
            dict(k='3 · Prueba de hábito', t='Repetir pese a un menor valor', l='La repetición habitual crece y la atención se estrecha con el entrenamiento.', tone='warm'),
            dict(k='4 · Alterar', t='Cambiar la disposición de la pantalla', l='Ambos efectos se revierten y luego los hábitos vuelven a acumularse.', hl=True)]),
),
# ---------------------------------------------------------------------------
dict(
    slug_en='2026-12-paper-similarity-weighted-utility', slug_es='2026-12-nota-utilidad-ponderada-similitud',
    match='Context Effects from Stimulus Generalization: A Similarity-Weighted Random Utility Model',
    authors='Pérez, O. D.', year=2026,
    title='Context Effects from Stimulus Generalization: A Similarity-Weighted Random Utility Model',
    venue='Zenodo', doi='10.5281/zenodo.20705721',
    en=dict(
        title='Why adding an option changes what we prefer: a lesson from animal learning',
        desc='Paper note on Pérez (2026), Zenodo. The Similarity-Weighted Utility model brings stimulus generalization into random utility theory and explains attraction, compromise and similarity effects, plus new predictions.',
        cats=['Choice modeling', 'Theory'],
        sig='Adding or removing an option can change which of the remaining options people prefer, something standard economic choice models struggle to explain. This paper borrows **stimulus generalization** from animal learning: value spreads between similar options, and very similar options also compete. Within the familiar logit framework, the model reproduces the classic context effects and makes new, testable predictions.',
        caption='The two processes in the Similarity-Weighted Utility model.',
        sections=[
            ('The problem, in plain words', '''
Suppose you are choosing between two phones, A and B. A third phone appears that is clearly worse than A but similar to it, and suddenly A looks more attractive (the **attraction** effect). Or a middle option makes the "compromise" more popular (the **compromise** effect). Or a new option similar to A steals choices mainly from A (the **similarity** effect). These **context effects** show that preferences are not fixed: they depend on the set of options on offer.
'''),
            ('@diagram', ''),
            ('The model', '''
The **Similarity-Weighted Utility (SWU)** model combines two processes that affect the systematic utility of each option. **Value spreads** between similar options, as in stimulus generalization in animal learning; and **very similar options compete** with each other. Choice then follows the usual logit rule of random utility theory.
'''),
            ('What it explains and predicts', '''
- It produces the **attraction, compromise and similarity** effects.
- The same setting accounts for **effects of decoy position**, an increase in preference for a target when a **superior but unavailable** option is presented, and **background contrast** when earlier options remain in memory.
- New predictions: **improving every option by the same amount can reverse a compromise preference** while leaving similarities and all binary choices unchanged; and an unavailable negative option can **shift the peak of preference away from itself**.
'''),
            ('Why this is important', '''
Context effects are usually explained with special-purpose models outside the random utility framework used in economics and transport. SWU shows they can arise from two well-understood learning processes inside that framework, connecting animal and cognitive psychology with economic choice modeling, and offering predictions that can be tested in choice experiments.
'''),
        ]),
    es=dict(
        title='Por qué agregar una opción cambia lo que preferimos: una lección del aprendizaje animal',
        desc='Nota sobre Pérez (2026), Zenodo. El modelo de Utilidad Ponderada por Similitud lleva la generalización de estímulos a la teoría de utilidad aleatoria y explica los efectos de atracción, compromiso y similitud, además de nuevas predicciones.',
        cats=['Modelos de elección', 'Teoría'],
        sig='Agregar o quitar una opción puede cambiar cuál de las opciones restantes prefieren las personas, algo que a los modelos económicos de elección estándar les cuesta explicar. Este artículo toma prestada la **generalización de estímulos** del aprendizaje animal: el valor se esparce entre opciones similares, y las opciones muy similares además compiten. Dentro del conocido marco logit, el modelo reproduce los efectos de contexto clásicos y hace predicciones nuevas y comprobables.',
        caption='Los dos procesos del modelo de Utilidad Ponderada por Similitud.',
        sections=[
            ('El problema, en simple', '''
Supón que eliges entre dos celulares, A y B. Aparece un tercero claramente peor que A pero parecido a él, y de pronto A se ve más atractivo (el efecto de **atracción**). O una opción intermedia hace más popular el "punto medio" (el efecto de **compromiso**). O una opción nueva parecida a A le quita elecciones sobre todo a A (el efecto de **similitud**). Estos **efectos de contexto** muestran que las preferencias no son fijas: dependen del conjunto de opciones disponibles.
'''),
            ('@diagram', ''),
            ('El modelo', '''
El modelo de **Utilidad Ponderada por Similitud (SWU)** combina dos procesos que afectan la utilidad sistemática de cada opción. **El valor se esparce** entre opciones similares, como en la generalización de estímulos del aprendizaje animal; y **las opciones muy similares compiten** entre sí. Luego la elección sigue la regla logit habitual de la teoría de utilidad aleatoria.
'''),
            ('Qué explica y qué predice', '''
- Produce los efectos de **atracción, compromiso y similitud**.
- El mismo planteamiento da cuenta de los **efectos de la posición del señuelo**, de un aumento en la preferencia por un objetivo cuando se presenta una opción **superior pero no disponible**, y del **contraste de fondo** cuando opciones anteriores siguen en la memoria.
- Predicciones nuevas: **mejorar todas las opciones en la misma cantidad puede revertir una preferencia de compromiso** sin cambiar las similitudes ni las elecciones binarias; y una opción negativa no disponible puede **desplazar el máximo de preferencia lejos de sí misma**.
'''),
            ('Por qué es importante', '''
Los efectos de contexto suelen explicarse con modelos ad hoc, fuera del marco de utilidad aleatoria que se usa en economía y transporte. SWU muestra que pueden surgir de dos procesos de aprendizaje bien conocidos dentro de ese marco, conectando la psicología animal y cognitiva con los modelos económicos de elección, y ofreciendo predicciones que se pueden poner a prueba en experimentos de elección.
'''),
        ]),
    diagram=dict(
        en=[dict(k='Generalization', t='Value spreads to similar options', l='As in stimulus generalization in animal learning.'),
            dict(k='Competition', t='Very similar options compete', l='Close neighbours take value from each other.', tone='warm'),
            dict(k='Logit choice', t='Context effects emerge', l='Attraction, compromise, similarity and new predictions.', hl=True)],
        es=[dict(k='Generalización', t='El valor se esparce a opciones similares', l='Como en la generalización de estímulos del aprendizaje animal.'),
            dict(k='Competencia', t='Las opciones muy similares compiten', l='Las opciones vecinas se quitan valor entre sí.', tone='warm'),
            dict(k='Elección logit', t='Surgen los efectos de contexto', l='Atracción, compromiso, similitud y nuevas predicciones.', hl=True)]),
),
# ---------------------------------------------------------------------------
dict(
    slug_en='2026-12-paper-multiattribute-q-learning', slug_es='2026-12-nota-q-learning-multiatributo',
    match='Multiattribute Q-Learning: Identification, Economic Interpretation and Behavioral Testing in a Route Choice Experiment',
    authors='Henríquez-Jara, B., Balbontín, C., & Pérez, O. D.', year=2026,
    title='Multiattribute Q-Learning: Identification, Economic Interpretation and Behavioral Testing in a Route Choice Experiment',
    venue='SSRN working paper', doi='10.2139/ssrn.6767936',
    en=dict(
        title='Teaching a learning model to value travel time and cost',
        desc='Paper note on Henríquez-Jara, Balbontín & Pérez (2026), SSRN. We extend Q-learning so that rewards have several attributes valued by subjective tastes, and test it in a route choice experiment.',
        cats=['Choice modeling', 'Reinforcement learning', 'Transport'],
        sig='Transport models usually assume people know what each option is worth, and learning models from psychology usually assume a single, known reward. Real trips have several attributes, such as time, cost and reliability, and people value them differently. We extend Q-learning to multiattribute rewards with individual taste parameters, show it can be reliably estimated and interpreted economically, and apply it to a route choice experiment.',
        caption='From a single reward to multiattribute rewards.',
        sections=[
            ('The problem, in plain words', '''
Random utility models, the workhorse of transport and economic choice modeling, describe choices well but say little about how experience changes them. Reinforcement learning models such as **Q-learning** do capture learning, through parameters like the learning rate, but treat the reward as one number whose value the modeler already knows. A commuter, however, experiences travel time, cost and comfort, and how much each matters is exactly what we want to estimate.
'''),
            ('@diagram', ''),
            ('What we did', '''
We extended Q-learning so that the reward from each choice is a function of several attributes, weighted by each person's **subjective taste parameters**. We showed that the model is **identifiable** and well behaved across different reward sizes, learning rates and sample sizes, and that **marginal rates of substitution**, such as the value of travel time, can be derived and interpreted directly. We then estimated it on a route choice experiment and extended it to capture differences between and within individuals.
'''),
            ('Why this is important', '''
The model keeps a simple and interpretable structure while adding the learning processes behind real choices. That opens the door to transport and policy analyses in which people's preferences are estimated together with how they learn from experience, for instance after a new route or fare is introduced.
'''),
        ]),
    es=dict(
        title='Enseñar a un modelo de aprendizaje a valorar el tiempo y el costo de viaje',
        desc='Nota sobre Henríquez-Jara, Balbontín y Pérez (2026), SSRN. Extendemos Q-learning para que las recompensas tengan varios atributos valorados según gustos subjetivos, y lo ponemos a prueba en un experimento de elección de ruta.',
        cats=['Modelos de elección', 'Aprendizaje por refuerzo', 'Transporte'],
        sig='Los modelos de transporte suelen suponer que las personas saben cuánto vale cada opción, y los modelos de aprendizaje de la psicología suelen suponer una única recompensa conocida. Los viajes reales tienen varios atributos, como tiempo, costo y confiabilidad, y las personas los valoran de forma distinta. Extendemos Q-learning a recompensas multiatributo con parámetros de gusto individuales, mostramos que puede estimarse de forma confiable e interpretarse económicamente, y lo aplicamos a un experimento de elección de ruta.',
        caption='De una recompensa única a recompensas multiatributo.',
        sections=[
            ('El problema, en simple', '''
Los modelos de utilidad aleatoria, la herramienta principal de los modelos de elección en transporte y economía, describen bien las elecciones pero dicen poco sobre cómo la experiencia las cambia. Los modelos de aprendizaje por refuerzo como **Q-learning** sí capturan el aprendizaje, mediante parámetros como la tasa de aprendizaje, pero tratan la recompensa como un número cuyo valor el modelador ya conoce. Quien viaja al trabajo, en cambio, experimenta tiempo de viaje, costo y comodidad, y cuánto importa cada uno es justamente lo que queremos estimar.
'''),
            ('@diagram', ''),
            ('Qué hicimos', '''
Extendimos Q-learning para que la recompensa de cada elección sea una función de varios atributos, ponderados por los **parámetros de gusto subjetivos** de cada persona. Mostramos que el modelo está **identificado** y se comporta bien con distintos tamaños de recompensa, tasas de aprendizaje y tamaños muestrales, y que las **tasas marginales de sustitución**, como el valor del tiempo de viaje, pueden derivarse e interpretarse directamente. Luego lo estimamos en un experimento de elección de ruta y lo extendimos para capturar diferencias entre e intra individuos.
'''),
            ('Por qué es importante', '''
El modelo mantiene una estructura simple e interpretable mientras incorpora los procesos de aprendizaje detrás de las elecciones reales. Eso abre la puerta a análisis de transporte y de políticas en que las preferencias se estiman junto con la forma en que las personas aprenden de la experiencia, por ejemplo después de que se introduce una nueva ruta o tarifa.
'''),
        ]),
    diagram=dict(
        en=[dict(k='Standard Q-learning', t='One reward, value known in advance', l='Learning rate captures how fast people update.'),
            dict(k='Multiattribute reward', t='Time, cost and more, weighted by tastes', l='Each person values each attribute differently.', tone='warm'),
            dict(k='Result', t='Identifiable and interpretable', l='Marginal rates of substitution, tested in a route choice experiment.', hl=True)],
        es=[dict(k='Q-learning estándar', t='Una recompensa de valor conocido', l='La tasa de aprendizaje capta cuán rápido se actualiza.'),
            dict(k='Recompensa multiatributo', t='Tiempo, costo y más, según los gustos', l='Cada persona valora cada atributo de forma distinta.', tone='warm'),
            dict(k='Resultado', t='Identificable e interpretable', l='Tasas marginales de sustitución, probado en un experimento de elección de ruta.', hl=True)]),
),
# ---------------------------------------------------------------------------
dict(
    slug_en='2026-12-paper-self-exclusion-sponsors', slug_es='2026-12-nota-autoexclusion-patrocinadores',
    match='Gamblers Against Social Barriers: A Survival Analysis of Chile&#x27;s Self-Exclusion System',
    authors='Pérez, O. D., Arenas, J., Sanclemente, M., & Sharman, S.', year=2026,
    title="Gamblers Against Social Barriers: A Survival Analysis of Chile's Self-Exclusion System",
    venue='Working paper, ISCI and Superintendencia de Casinos de Juego',
    en=dict(
        title='Who helps gamblers stay excluded? The role of family in Chile\'s self-exclusion system',
        desc="Paper note on Pérez, Arenas, Sanclemente & Sharman (2026), working paper. In Chile, leaving self-exclusion requires a sponsor's consent; having a close family member as sponsor is associated with much longer exclusions.",
        cats=['Public policy', 'Gambling'],
        sig="Self-exclusion lets people ban themselves from casinos. In most countries, leaving the program is the gambler's own decision; in Chile, it requires the consent of a sponsor nominated by the participant. Using the national registry, we found that people whose sponsor was a close family member stayed excluded roughly twice as long, and that switching to a family sponsor was followed by a lower chance of leaving.",
        caption='Schematic of the self-exclusion process and main findings.',
        sections=[
            ('The question, in plain words', '''
Self-exclusion programs are a key tool of responsible gambling policy, but many participants leave them early. Chile's system has an unusual feature: to revoke an exclusion, the participant needs the consent of a **sponsor** they nominate at enrollment and may later replace. We asked whether the relationship with that sponsor, and later changes of sponsor, relate to how long people remain excluded.
'''),
            ('@diagram', ''),
            ('What we did', '''
We analyzed records from Chile's self-exclusion registry from 2019 to 2025: 3,825 participants and 1,753 revocations. We modelled the time to first revocation with survival analysis, taking into account the relationship with the first sponsor, the direction of any replacements, previous rejected requests, and the three-month waiting period after a replacement.
'''),
            ('What we found', '''
- Participants whose first sponsor was a **close family member** had a **lower revocation hazard** than those who nominated a partner (hazard ratio 0.67), with a median time to revocation of **40.4 months**, against 20 to 22 months in the other groups.
- **Replacing a non-family sponsor with a close family member** was followed by a lower hazard (0.59); the reverse change showed no detectable difference.
- Each **rejected request**, and each replacement once its waiting period had ended, was associated with a **higher hazard**, with many revocations right after that period.
'''),
            ('Why this is important', '''
The sponsor appears to work as a **social commitment device**. The results point to concrete moments when participants may benefit from support, such as after a rejected request or when a waiting period ends, and they inform how self-exclusion systems can be designed. This work is part of a formal collaboration between ISCI and Chile's Superintendencia de Casinos de Juego.
'''),
        ]),
    es=dict(
        title='¿Quién ayuda a los jugadores a mantenerse autoexcluidos? El papel de la familia en el sistema chileno',
        desc='Nota sobre Pérez, Arenas, Sanclemente y Sharman (2026), documento de trabajo. En Chile, salir de la autoexclusión requiere el consentimiento de un patrocinador; tener a un familiar cercano como patrocinador se asocia con exclusiones mucho más largas.',
        cats=['Políticas públicas', 'Juego y apuestas'],
        sig='La autoexclusión permite a las personas prohibirse a sí mismas el ingreso a los casinos. En la mayoría de los países, salir del programa es decisión del propio jugador; en Chile, requiere el consentimiento de un patrocinador nominado por el participante. Usando el registro nacional, encontramos que las personas cuyo patrocinador era un familiar cercano permanecían excluidas aproximadamente el doble de tiempo, y que cambiar a un patrocinador familiar era seguido por una menor probabilidad de salir.',
        caption='Esquema del proceso de autoexclusión y los hallazgos principales.',
        sections=[
            ('La pregunta, en simple', '''
Los programas de autoexclusión son una herramienta clave de las políticas de juego responsable, pero muchos participantes los abandonan temprano. El sistema chileno tiene una característica poco común: para revocar una exclusión, el participante necesita el consentimiento de un **patrocinador** que nomina al inscribirse y que puede reemplazar después. Nos preguntamos si la relación con ese patrocinador, y los cambios posteriores de patrocinador, se relacionan con cuánto tiempo permanecen excluidas las personas.
'''),
            ('@diagram', ''),
            ('Qué hicimos', '''
Analizamos los registros de autoexclusión de Chile entre 2019 y 2025: 3.825 participantes y 1.753 revocaciones. Modelamos el tiempo hasta la primera revocación con análisis de supervivencia, considerando la relación con el primer patrocinador, la dirección de los reemplazos, las solicitudes rechazadas previas y el período de espera de tres meses después de un reemplazo.
'''),
            ('Qué encontramos', '''
- Los participantes cuyo primer patrocinador era un **familiar cercano** tuvieron un **menor riesgo de revocación** que quienes nominaron a su pareja (razón de riesgo 0,67), con una mediana de tiempo hasta la revocación de **40,4 meses**, frente a 20 a 22 meses en los otros grupos.
- **Reemplazar a un patrocinador no familiar por un familiar cercano** fue seguido de un menor riesgo (0,59); el cambio inverso no mostró una diferencia detectable.
- Cada **solicitud rechazada**, y cada reemplazo una vez terminado su período de espera, se asoció a un **mayor riesgo**, con muchas revocaciones justo después de ese período.
'''),
            ('Por qué es importante', '''
El patrocinador parece funcionar como un **mecanismo de compromiso social**. Los resultados apuntan a momentos concretos en que los participantes podrían beneficiarse de apoyo, como después de una solicitud rechazada o cuando termina un período de espera, y orientan el diseño de los sistemas de autoexclusión. Este trabajo es parte de una colaboración formal entre el ISCI y la Superintendencia de Casinos de Juego.
'''),
        ]),
    diagram=dict(
        en=[dict(k='Enrollment', t='The gambler nominates a sponsor', l='Revoking the exclusion requires the sponsor\'s consent.'),
            dict(k='Registry data', t='3,825 participants, 2019-2025', l='Survival analysis of the time to first revocation.'),
            dict(k='Family sponsor', t='Longer exclusions', l='Median 40.4 months versus 20 to 22 months in the other groups.', hl=True),
            dict(k='Risk points', t='Rejections and waiting periods', l='Revocation risk rises after a rejected request and after waiting periods end.', tone='warm')],
        es=[dict(k='Inscripción', t='El jugador nomina a un patrocinador', l='Revocar la exclusión requiere el consentimiento del patrocinador.'),
            dict(k='Datos del registro', t='3.825 participantes, 2019-2025', l='Análisis de supervivencia del tiempo hasta la primera revocación.'),
            dict(k='Patrocinador familiar', t='Exclusiones más largas', l='Mediana de 40,4 meses frente a 20 a 22 meses en los otros grupos.', hl=True),
            dict(k='Momentos de riesgo', t='Rechazos y períodos de espera', l='El riesgo de revocar sube tras una solicitud rechazada y al terminar los períodos de espera.', tone='warm')]),
),
# ---------------------------------------------------------------------------
dict(
    slug_en='2026-12-paper-habituation-heterogeneity', slug_es='2026-12-nota-heterogeneidad-habituacion',
    match='What group averages hide: differences in human eyeblink habituation curves',
    authors='Pérez, O. D., Cancino, N., Hermosilla, D., Soto, F. A., & Vogel, E. H.', year=2026,
    title='What group averages hide: differences in human eyeblink habituation curves',
    venue='Learning and Motivation (in press)', venue_es='Learning and Motivation (en prensa)',
    en=dict(
        title='The average learner may not exist: individual curves in habituation',
        desc='Paper note on Pérez, Cancino, Hermosilla, Soto & Vogel (2026), Learning and Motivation (in press). Fitting habituation curves person by person shows that the shape of the group average does not describe the typical individual.',
        cats=['Learning theory', 'Methods'],
        sig='Learning is often summarized by plotting a group\'s average response across trials, and the shape of that curve is used to draw theoretical and clinical conclusions. Using eyeblink habituation data from 157 people, we show that no single curve shape describes most individuals, and that the shape chosen for the group average differed from the most common individual shape in every group. Averaging itself can create a misleading curve.',
        caption='Why a group average can mislead.',
        sections=[
            ('The question, in plain words', '''
**Habituation** is one of the simplest forms of learning: when a stimulus is repeated, the response to it decreases. Researchers often describe habituation with a **curve**: the average response plotted against stimulus repetitions. The curve's shape (linear, curved, levelling off, or first rising and then falling) is used to characterize what drives habituation and to compare individuals and clinical groups. But does the shape of the average reflect the shape for each person?
'''),
            ('@diagram', ''),
            ('What we did and found', '''
We analyzed archived human eyeblink habituation data from **157 participants** in four groups, fitting five candidate functions separately to each person and to the corresponding group average.

- **No single function characterized most individuals.**
- The model selected for the group average **differed from the most frequent individual model in all four groups**.
- When groups were pooled, the average favoured a **dual-process** form that matched the individual plurality in none of them.
- Simulations showed that **averaging heterogeneous individual trajectories can itself produce** a group curve that favours a more complex model.
'''),
            ('Why this is important', '''
Group-averaged habituation curves should not be treated as direct descriptions of the typical individual. This matters for theories that rely on the shape of learning curves, and for clinical work that uses habituation profiles to characterize people. It is a reminder, relevant well beyond habituation, that individual differences can be hidden, or even distorted, by averages.
'''),
        ]),
    es=dict(
        title='El aprendiz promedio podría no existir: curvas individuales en la habituación',
        desc='Nota sobre Pérez, Cancino, Hermosilla, Soto y Vogel (2026), Learning and Motivation (en prensa). Ajustar curvas de habituación persona por persona muestra que la forma del promedio grupal no describe al individuo típico.',
        cats=['Teoría del aprendizaje', 'Métodos'],
        sig='El aprendizaje suele resumirse graficando la respuesta promedio de un grupo a lo largo de los ensayos, y la forma de esa curva se usa para sacar conclusiones teóricas y clínicas. Con datos de habituación del parpadeo de 157 personas mostramos que ninguna forma de curva describe a la mayoría de los individuos, y que la forma elegida para el promedio grupal difirió de la forma individual más común en todos los grupos. El promedio mismo puede crear una curva engañosa.',
        caption='Por qué un promedio grupal puede engañar.',
        sections=[
            ('La pregunta, en simple', '''
La **habituación** es una de las formas más simples de aprendizaje: cuando un estímulo se repite, la respuesta a él disminuye. Los investigadores suelen describir la habituación con una **curva**: la respuesta promedio graficada contra las repeticiones del estímulo. La forma de la curva (lineal, curva, que se estabiliza, o que primero sube y luego baja) se usa para caracterizar qué impulsa la habituación y para comparar individuos y grupos clínicos. Pero ¿refleja la forma del promedio la forma de cada persona?
'''),
            ('@diagram', ''),
            ('Qué hicimos y encontramos', '''
Analizamos datos archivados de habituación del parpadeo de **157 participantes** en cuatro grupos, ajustando cinco funciones candidatas por separado a cada persona y al promedio de su grupo.

- **Ninguna función caracterizó a la mayoría de los individuos.**
- El modelo seleccionado para el promedio grupal **difirió del modelo individual más frecuente en los cuatro grupos**.
- Al juntar los grupos, el promedio favoreció una forma de **doble proceso** que no coincidía con la pluralidad individual en ninguno de ellos.
- Las simulaciones mostraron que **promediar trayectorias individuales heterogéneas puede por sí solo producir** una curva grupal que favorece un modelo más complejo.
'''),
            ('Por qué es importante', '''
Las curvas de habituación promediadas por grupo no deberían tratarse como descripciones directas de la trayectoria individual típica. Esto importa para las teorías que dependen de la forma de las curvas de aprendizaje y para el trabajo clínico que usa perfiles de habituación para caracterizar a las personas. Es un recordatorio, relevante mucho más allá de la habituación, de que las diferencias individuales pueden quedar ocultas, o incluso distorsionadas, por los promedios.
'''),
        ]),
    diagram=dict(
        en=[dict(k='Individuals', t='157 people, five candidate curves', l='Each person\'s habituation curve is fitted separately.'),
            dict(k='Heterogeneity', t='No single shape fits most people', l='Linear, curved, asymptotic and mixed shapes all appear.', tone='warm'),
            dict(k='Group average', t='A shape that matches no group\'s majority', l='Averaging itself can favour a more complex model.', hl=True)],
        es=[dict(k='Individuos', t='157 personas, cinco curvas candidatas', l='La curva de habituación de cada persona se ajusta por separado.'),
            dict(k='Heterogeneidad', t='Ninguna forma describe a la mayoría', l='Aparecen formas lineales, curvas, asintóticas y mixtas.', tone='warm'),
            dict(k='Promedio grupal', t='Una forma que no coincide con la mayoría', l='El promedio mismo puede favorecer un modelo más complejo.', hl=True)]),
),
]
