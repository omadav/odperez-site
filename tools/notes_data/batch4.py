# Paper notes, batch 4: eye-tracking methods, habits in transport, gambling policy,
# and the rate-correlation chapter. Written from the published abstracts.

NOTES = [
# ---------------------------------------------------------------------------
dict(
    slug_en='2026-12-paper-web-eye-tracking', slug_es='2026-12-nota-eye-tracking-web',
    match='In-lab versus web-based eye-tracking in decision-making: A systematic comparison on multiple display-size conditions mimicking common electronic devices',
    authors='Muñoz, S., Maksimenko, V., Henríquez-Jara, B., Bansal, P., & Pérez, O. D.', year=2025,
    title='In-lab versus web-based eye-tracking in decision-making: A systematic comparison on multiple display-size conditions mimicking common electronic devices',
    venue='Behavior Research Methods, 57(12), 339', doi='10.3758/s13428-025-02867-0',
    preprint='https://doi.org/10.2139/ssrn.5201236',
    en=dict(
        title='Can a webcam replace a lab eye-tracker for studying decisions?',
        desc='Paper note on Muñoz, Maksimenko, Henríquez-Jara, Bansal & Pérez (2025), Behavior Research Methods. We compared a research-grade eye-tracker with webcam-based tracking across screen sizes that mimic common devices.',
        cats=['Methods', 'Attention', 'Choice modeling'],
        sig='Where people look tells us a lot about how they decide, but lab eye-trackers are expensive and tie studies to a laboratory. Webcam-based tracking could take these studies online, to many more and more diverse participants. We ran a systematic comparison of an in-lab EyeLink system and the webcam-based WebGazer in decision-making tasks, across display sizes that mimic everyday devices. On larger displays and simpler tasks, the webcam gave gaze patterns and model estimates comparable to the lab system; on small displays and complex choices, its reliability dropped.',
        caption='Schematic of the comparison and main result.',
        sections=[
            ('The question, in plain words', '''
Eye movements are a window into decisions: what people look at, for how long and in what order predicts what they choose, and computational models of choice increasingly use gaze as an input. The standard tool is an infrared eye-tracker in the lab, which is precise but costly and limits studies to small samples who can come to the lab. Software such as **WebGazer** estimates gaze from an ordinary webcam in the browser. The question is whether it is good enough for decision-making research, and under which conditions.
'''),
            ('@diagram', ''),
            ('What we did', '''
Participants made choices in **discrete-choice experiments** of the kind used in economics and transport research, while their gaze was recorded with a lab-grade **EyeLink** system and with **WebGazer**. We varied the **size of the display** to mimic common electronic devices, and the **complexity of the choice matrix**. To compare like with like, WebGazer's raw gaze samples were parsed offline into fixations, so that both systems produced the same kind of events. We then compared gaze patterns and the parameters that computational models of choice inferred from each system's data.
'''),
            ('What we found', '''
- On **larger displays and simpler tasks**, WebGazer produced **gaze patterns and model-based inferences comparable to EyeLink**.
- Its **reliability diminished on smaller displays** and with **more complex choice matrices**.
'''),
            ('Why this is important', '''
Web-based eye-tracking can make attention research cheaper, larger and more representative, but only if researchers know its limits. This paper offers a systematic, practical guide: online gaze data can stand in for lab data when the screen is large enough and the choice display is simple, and should be treated with caution otherwise. It is the methodological basis for the attention work in our lab, including our study of [attentional habits in economic choice](../2026-12-paper-attentional-habits-choice/index.html).
'''),
        ]),
    es=dict(
        title='¿Puede una cámara web reemplazar a un equipo de seguimiento ocular de laboratorio para estudiar decisiones?',
        desc='Nota sobre Muñoz, Maksimenko, Henríquez-Jara, Bansal y Pérez (2025), Behavior Research Methods. Comparamos un equipo de seguimiento ocular de investigación con el seguimiento ocular por cámara web, en tamaños de pantalla que imitan dispositivos comunes.',
        cats=['Métodos', 'Atención', 'Modelos de elección'],
        sig='Dónde mira una persona dice mucho sobre cómo decide, pero los equipos de seguimiento ocular (eye-trackers) de laboratorio son caros y atan los estudios a un laboratorio. El seguimiento ocular con cámara web podría llevar estos estudios a internet, con muchos más participantes y más diversos. Hicimos una comparación sistemática entre un sistema EyeLink de laboratorio y WebGazer, basado en cámara web, en tareas de decisión y con tamaños de pantalla que imitan dispositivos cotidianos. En pantallas grandes y tareas simples, la cámara web entregó patrones de mirada y estimaciones de modelos comparables a las del laboratorio; en pantallas pequeñas y elecciones complejas, su confiabilidad disminuyó.',
        caption='Esquema de la comparación y el resultado principal.',
        sections=[
            ('La pregunta, en simple', '''
Los movimientos oculares son una ventana a las decisiones: qué mira una persona, por cuánto tiempo y en qué orden predice lo que elige, y los modelos computacionales de elección usan cada vez más la mirada como insumo. La herramienta estándar es un equipo infrarrojo de seguimiento ocular de laboratorio, preciso pero costoso, que limita los estudios a muestras pequeñas que pueden ir al laboratorio. Programas como **WebGazer** estiman la mirada con una cámara web común desde el navegador. La pregunta es si es suficientemente bueno para investigar decisiones, y bajo qué condiciones.
'''),
            ('@diagram', ''),
            ('Qué hicimos', '''
Los participantes eligieron en **experimentos de elección discreta** como los que se usan en economía y transporte, mientras su mirada se registraba con un sistema **EyeLink** de laboratorio y con **WebGazer**. Variamos el **tamaño de la pantalla** para imitar dispositivos electrónicos comunes, y la **complejidad de la matriz de elección**. Para comparar lo comparable, las muestras de mirada de WebGazer se procesaron después en fijaciones, de modo que ambos sistemas produjeran el mismo tipo de eventos. Luego comparamos los patrones de mirada y los parámetros que los modelos computacionales de elección infirieron a partir de los datos de cada sistema.
'''),
            ('Qué encontramos', '''
- En **pantallas grandes y tareas simples**, WebGazer produjo **patrones de mirada e inferencias de modelos comparables a EyeLink**.
- Su **confiabilidad disminuyó en pantallas pequeñas** y con **matrices de elección más complejas**.
'''),
            ('Por qué es importante', '''
El seguimiento ocular en línea puede hacer la investigación sobre atención más barata, más grande y más representativa, pero solo si se conocen sus límites. Este artículo ofrece una guía sistemática y práctica: los datos de mirada en línea pueden reemplazar a los de laboratorio cuando la pantalla es suficientemente grande y la elección es simple, y deben tratarse con cautela en otros casos. Es la base metodológica del trabajo sobre atención de nuestro laboratorio, incluido nuestro estudio de [hábitos atencionales en la elección económica](../2026-12-nota-habitos-atencionales-eleccion/index.html).
'''),
        ]),
    diagram=dict(
        en=[dict(k='Lab', t='EyeLink eye-tracker', l='Infrared, research grade, in the laboratory.'),
            dict(k='Web', t='WebGazer on a webcam', l='Gaze estimated in the browser from an ordinary camera.'),
            dict(k='Compare', t='Same choices, several screen sizes', l='Gaze patterns and choice-model parameters from each system.', tone='warm'),
            dict(k='Result', t='Good on large, simple displays', l='Less reliable on small screens and complex choices.', hl=True)],
        es=[dict(k='Laboratorio', t='Equipo EyeLink', l='Infrarrojo, de grado de investigación, en el laboratorio.'),
            dict(k='Web', t='WebGazer con cámara web', l='Mirada estimada en el navegador con una cámara común.'),
            dict(k='Comparar', t='Mismas elecciones, varios tamaños de pantalla', l='Patrones de mirada y parámetros de modelos de elección de cada sistema.', tone='warm'),
            dict(k='Resultado', t='Bien en pantallas grandes y simples', l='Menos confiable en pantallas pequeñas y elecciones complejas.', hl=True)]),
),
# ---------------------------------------------------------------------------
dict(
    slug_en='2026-12-paper-habits-transport', slug_es='2026-12-nota-habitos-transporte',
    match='Habits and the subexploration of better transportation options: a dual-system approach',
    authors='Henríquez-Jara, B., Munizaga, M., Guevara, C. A., & Pérez, O. D.', year=2025,
    title='Habits and the subexploration of better transportation options: a dual-system approach',
    venue='Travel Behaviour and Society, 38, 100877', doi='10.1016/j.tbs.2024.100877',
    preprint='https://doi.org/10.2139/ssrn.4578223',
    en=dict(
        title='Why commuters miss better routes: habits and the failure to explore',
        desc='Paper note on Henríquez-Jara, Munizaga, Guevara & Pérez (2025), Travel Behaviour and Society. Bringing dual-system theory from psychology into travel behavior, we show that more habitual people are less likely to try a new, better option.',
        cats=['Actions & Habits', 'Transport', 'Choice modeling'],
        sig='When a strike closed parts of the London Underground in 2014, many commuters were forced onto new routes, and some found them faster and kept them. Why had they not tried them before? We brought **dual-system theory**, the distinction between habitual and goal-directed control, into transport research. In two experiments, people whose choices were more habitual were less likely to try a new and objectively better travel option. Habits can leave better options underused, with direct implications for transport policy.',
        caption='Schematic of the experiments.',
        sections=[
            ('The question, in plain words', '''
Transport models usually assume that travelers weigh the time, cost and comfort of each option and pick the best. But much of daily travel is automatic: we take the same bus at the same time without deliberating. Psychology distinguishes **goal-directed** choices, guided by their expected consequences, from **habits**, triggered by familiar situations. If habits dominate, people may simply never try new options, even better ones, and demand forecasts that ignore habits can go wrong.
'''),
            ('@diagram', ''),
            ('What we did', '''
In two behavioral experiments, participants repeatedly chose between **two bus options**. Later, a **third, objectively better option** became available. We then asked who explored the new option and who kept choosing as before, relating exploration to how habitual each person's choices were.
'''),
            ('What we found', '''
- **More habitual participants were less likely to explore the new, better option**, and so made more suboptimal choices.
- **Stress** also influenced how strongly habits drove these choices.
'''),
            ('Why this is important', '''
A new bus route, metro line or cycle lane can be underused not because it is worse, but because habitual travelers never try it. The paper argues that transport policy should take habits into account, for example with interventions that encourage deliberate choice at the moment new options appear. It is part of Bastián Henríquez-Jara's doctoral work at the University of Chile, and our later [multiattribute Q-learning](../2026-12-paper-multiattribute-q-learning/index.html) paper develops the learning models needed to study this kind of choice.
'''),
        ]),
    es=dict(
        title='Por qué no descubrimos rutas mejores: los hábitos y la falta de exploración',
        desc='Nota sobre Henríquez-Jara, Munizaga, Guevara y Pérez (2025), Travel Behaviour and Society. Llevando la teoría del sistema dual de la psicología al comportamiento de viaje, mostramos que las personas más habituales tienen menos probabilidad de probar una opción nueva y mejor.',
        cats=['Acciones y hábitos', 'Transporte', 'Modelos de elección'],
        sig='Cuando un paro cerró parte del metro de Londres en 2014, muchos usuarios tuvieron que usar rutas nuevas, y algunos descubrieron que eran más rápidas y se quedaron con ellas. ¿Por qué no las habían probado antes? Llevamos la **teoría del sistema dual**, la distinción entre control habitual y dirigido a metas, a la investigación en transporte. En dos experimentos, las personas cuyas elecciones eran más habituales tuvieron menos probabilidad de probar una opción de viaje nueva y objetivamente mejor. Los hábitos pueden dejar subutilizadas opciones mejores, con consecuencias directas para la política de transporte.',
        caption='Esquema de los experimentos.',
        sections=[
            ('La pregunta, en simple', '''
Los modelos de transporte suelen suponer que los viajeros sopesan el tiempo, el costo y la comodidad de cada opción y eligen la mejor. Pero gran parte de los viajes diarios es automática: tomamos la misma micro a la misma hora sin deliberar. La psicología distingue las elecciones **dirigidas a metas**, guiadas por sus consecuencias esperadas, de los **hábitos**, gatillados por situaciones familiares. Si dominan los hábitos, las personas pueden simplemente no probar nunca opciones nuevas, aunque sean mejores, y las proyecciones de demanda que ignoran los hábitos pueden fallar.
'''),
            ('@diagram', ''),
            ('Qué hicimos', '''
En dos experimentos conductuales, los participantes eligieron repetidamente entre **dos opciones de bus**. Más tarde apareció una **tercera opción, objetivamente mejor**. Luego vimos quién exploraba la opción nueva y quién seguía eligiendo como antes, relacionando la exploración con cuán habituales eran las elecciones de cada persona.
'''),
            ('Qué encontramos', '''
- **Los participantes más habituales tuvieron menos probabilidad de explorar la opción nueva y mejor**, y por eso tomaron más decisiones subóptimas.
- **El estrés** también influyó en cuánto guiaban los hábitos estas elecciones.
'''),
            ('Por qué es importante', '''
Una nueva ruta de buses, línea de metro o ciclovía puede quedar subutilizada no porque sea peor, sino porque los viajeros habituales nunca la prueban. El artículo plantea que la política de transporte debe considerar los hábitos, por ejemplo con intervenciones que fomenten la elección deliberada justo cuando aparecen opciones nuevas. Es parte del doctorado de Bastián Henríquez-Jara en la Universidad de Chile, y nuestro trabajo posterior sobre [Q-learning multiatributo](../2026-12-nota-q-learning-multiatributo/index.html) desarrolla los modelos de aprendizaje necesarios para estudiar este tipo de elección.
'''),
        ]),
    diagram=dict(
        en=[dict(k='1 · Routine', t='Two bus options', l='Participants choose repeatedly between the same two options.'),
            dict(k='2 · Novelty', t='A better option appears', l='A third option is objectively better than both.'),
            dict(k='3 · Result', t='Habitual people explore less', l='They keep their routine and miss the better option.', hl=True)],
        es=[dict(k='1 · Rutina', t='Dos opciones de bus', l='Los participantes eligen repetidamente entre las mismas dos opciones.'),
            dict(k='2 · Novedad', t='Aparece una opción mejor', l='Una tercera opción es objetivamente mejor que ambas.'),
            dict(k='3 · Resultado', t='Los más habituales exploran menos', l='Mantienen su rutina y no descubren la opción mejor.', hl=True)]),
),
# ---------------------------------------------------------------------------
dict(
    slug_en='2026-12-paper-chile-offside', slug_es='2026-12-nota-chile-offside',
    match='Chile offside: The urgency of a Responsible Gambling Policy',
    authors='Muñoz, P., Sanclemente, M., Arenas, J., & Pérez, O. D.', year=2025,
    title='Chile offside: The urgency of a Responsible Gambling Policy',
    venue='SSRN working paper', doi='10.2139/ssrn.5563918',
    en=dict(
        title='Chile offside: online gambling is growing faster than its rules',
        desc='Paper note on Muñoz, Sanclemente, Arenas & Pérez (2025), SSRN. A comparison of responsible gambling regulation in leading jurisdictions, a description of Chile\'s self-exclusion system, and what the online betting bill needs.',
        cats=['Gambling', 'Public policy'],
        sig='Chile is one of the most developed countries in Latin America, yet it lacks a comprehensive framework to reduce the harm caused by online gambling. We compare responsible gambling regulation in leading jurisdictions, describe the self-exclusion system currently in place in Chile, and discuss what the country needs in light of the Online Betting Platforms Bill debated in Congress.',
        caption='The three parts of the paper.',
        sections=[
            ('The problem, in plain words', '''
Online betting has grown quickly in Chile, much of it on platforms that operate outside local regulation. Gambling can cause serious harm to a minority of players and their families, and countries that regulate it well do more than collect taxes: they require tools that help people control or stop their gambling. Chile is debating a bill to regulate online betting platforms, and this paper asks what a responsible gambling policy should include.
'''),
            ('@diagram', ''),
            ('What we did', '''
We **compared regulatory approaches in leading jurisdictions** to place Chile's responsible gambling context in perspective. We then **described and characterized the self-exclusion system** currently implemented in Chile, which lets people ask to be barred from gambling venues. Finally, we **discussed Chile's regulatory needs** in light of the Online Betting Platforms Bill.
'''),
            ('Why this is important', '''
Regulation of online gambling in Chile is being decided now, and evidence on what works elsewhere, and on how Chile's existing tools are used, can shape that law. The paper connects with our empirical analysis of [who uses self-exclusion in Chile and what predicts leaving it](../2026-12-paper-self-exclusion-sponsors/index.html), part of the gambling research in the [Neuropolicy Lab](https://neuropolicylab.com).
'''),
        ]),
    es=dict(
        title='Chile en offside: el juego en línea crece más rápido que sus reglas',
        desc='Nota sobre Muñoz, Sanclemente, Arenas y Pérez (2025), SSRN. Una comparación de la regulación del juego responsable en jurisdicciones líderes, una descripción del sistema de autoexclusión chileno y lo que necesita el proyecto de ley de apuestas en línea.',
        cats=['Juego y apuestas', 'Políticas públicas'],
        sig='Chile es uno de los países más desarrollados de América Latina, pero carece de un marco integral para reducir el daño que causa el juego en línea. Comparamos la regulación del juego responsable en jurisdicciones líderes, describimos el sistema de autoexclusión que existe hoy en Chile y discutimos lo que el país necesita a la luz del proyecto de ley de plataformas de apuestas en línea que se debate en el Congreso.',
        caption='Las tres partes del artículo.',
        sections=[
            ('El problema, en simple', '''
Las apuestas en línea han crecido rápidamente en Chile, gran parte en plataformas que operan fuera de la regulación local. El juego puede causar un daño serio a una minoría de jugadores y a sus familias, y los países que lo regulan bien hacen más que cobrar impuestos: exigen herramientas que ayuden a las personas a controlar o detener su juego. Chile discute un proyecto de ley para regular las plataformas de apuestas en línea, y este artículo pregunta qué debería incluir una política de juego responsable.
'''),
            ('@diagram', ''),
            ('Qué hicimos', '''
**Comparamos los enfoques regulatorios de jurisdicciones líderes** para poner en perspectiva el contexto chileno de juego responsable. Luego **describimos y caracterizamos el sistema de autoexclusión** que hoy existe en Chile, que permite a las personas pedir que se les prohíba la entrada a los recintos de juego. Por último, **discutimos las necesidades regulatorias de Chile** a la luz del proyecto de ley de plataformas de apuestas en línea.
'''),
            ('Por qué es importante', '''
La regulación del juego en línea en Chile se está decidiendo ahora, y la evidencia sobre lo que funciona en otros países, y sobre cómo se usan las herramientas que ya existen en Chile, puede dar forma a esa ley. El artículo se conecta con nuestro análisis empírico de [quiénes usan la autoexclusión en Chile y qué predice que la abandonen](../2026-12-nota-autoexclusion-patrocinadores/index.html), parte de la investigación sobre juego del [Neuropolicy Lab](https://neuropolicylab.com).
'''),
        ]),
    diagram=dict(
        en=[dict(k='1 · Compare', t='Leading jurisdictions', l='How responsible gambling is regulated elsewhere.'),
            dict(k='2 · Describe', t='Chile\'s self-exclusion system', l='The main harm-reduction tool already in place.'),
            dict(k='3 · Recommend', t='What the bill needs', l='Regulatory needs for the Online Betting Platforms Bill.', hl=True)],
        es=[dict(k='1 · Comparar', t='Jurisdicciones líderes', l='Cómo se regula el juego responsable en otros países.'),
            dict(k='2 · Describir', t='El sistema de autoexclusión chileno', l='La principal herramienta de reducción de daño que ya existe.'),
            dict(k='3 · Proponer', t='Lo que necesita la ley', l='Necesidades regulatorias del proyecto de ley de apuestas en línea.', hl=True)]),
),
# ---------------------------------------------------------------------------
dict(
    slug_en='2026-12-paper-rate-correlation-update', slug_es='2026-12-nota-correlacion-tasas-actualizacion',
    match='The Rate-Correlation Theory of Goal-Directed Behavior: An Update',
    authors='Pérez, O. D.', year=2024,
    title='The Rate-Correlation Theory of Goal-Directed Behavior: An Update',
    venue='In Habits: Their Definition, Neurobiology, and Role in Addiction (pp. 69-86). Springer', doi='10.1007/978-3-031-55889-4_4',
    en=dict(
        title='Knowing what your actions do: an old idea about rates, updated',
        desc='Paper note on Pérez (2024), book chapter. An update of the rate-correlation theory, which explains goal-directed behavior by the correlation between how often we act and how often we are rewarded.',
        cats=['Actions & Habits', 'Theory'],
        sig='More than half a century ago, William Baum proposed analysing behavior in terms of **rates** of activity over time rather than single responses. This chapter reviews evidence that such a framework could underlie goal-directed control: actions are performed more often, and are more sensitive to changes in the value of their outcome, when the rate of acting is strongly correlated with the rate of reward. Combined with a reinforcement-learning account of habits, the theory explains a wide range of animal data.',
        caption='The two systems of the theory.',
        sections=[
            ('The idea, in plain words', '''
How does an animal, or a person, know that its actions matter? One answer is moment by moment: an action is followed closely by a reward, and the link between them is strengthened. The rate-correlation answer is different. Over a period of time, the learner compares **how often it acts** with **how often rewards arrive**. If periods of more acting go with periods of more reward, the action is experienced as causing the reward, and it is controlled by the value of that reward: it is **goal-directed**.
'''),
            ('@diagram', ''),
            ('What the chapter does', '''
The chapter traces the idea back to Baum's molar analysis of behavior and reviews the animal experiments suggesting that the correlation between response rate and reward rate controls goal-directed behavior. It then presents the current version of the theory, in which this **rate-correlation system** works alongside a **habit system** learned by a reinforcement-learning algorithm based on contiguity between responses and rewards, as developed in our [theory of actions and habits](../2026-12-paper-theory-actions-habits/index.html).
'''),
            ('Why this is important', '''
Many theories explain habits, but fewer explain what makes an action goal-directed in the first place. The rate-correlation theory offers a concrete, testable answer, and accounts for findings such as the greater goal-directed control on ratio schedules than on interval schedules. We have since tested its predictions in humans, for example in [rate correlation in human instrumental behavior](../2026-12-paper-rate-correlation-humans/index.html) and in experiments on [delayed rewards](../2026-12-paper-delayed-rewards/index.html).
'''),
        ]),
    es=dict(
        title='Saber qué hacen nuestras acciones: una vieja idea sobre tasas, actualizada',
        desc='Nota sobre Pérez (2024), capítulo de libro. Una actualización de la teoría de correlación de tasas, que explica la conducta dirigida a metas por la correlación entre cuán a menudo actuamos y cuán a menudo somos recompensados.',
        cats=['Acciones y hábitos', 'Teoría'],
        sig='Hace más de medio siglo, William Baum propuso analizar la conducta en términos de **tasas** de actividad en el tiempo y no de respuestas aisladas. Este capítulo revisa la evidencia de que ese marco podría estar a la base del control dirigido a metas: las acciones se realizan más a menudo, y son más sensibles a cambios en el valor de su consecuencia, cuando la tasa de acción está fuertemente correlacionada con la tasa de recompensa. Combinada con una explicación de los hábitos basada en aprendizaje por refuerzo, la teoría explica una amplia gama de datos en animales.',
        caption='Los dos sistemas de la teoría.',
        sections=[
            ('La idea, en simple', '''
¿Cómo sabe un animal, o una persona, que sus acciones importan? Una respuesta es momento a momento: a una acción le sigue de cerca una recompensa, y se fortalece el vínculo entre ambas. La respuesta de la correlación de tasas es distinta. A lo largo de un periodo, quien aprende compara **cuán a menudo actúa** con **cuán a menudo llegan las recompensas**. Si los periodos de más acción coinciden con periodos de más recompensa, la acción se experimenta como causa de la recompensa y queda controlada por el valor de esa recompensa: es **dirigida a metas**.
'''),
            ('@diagram', ''),
            ('Qué hace el capítulo', '''
El capítulo rastrea la idea hasta el análisis molar de la conducta de Baum y revisa los experimentos con animales que sugieren que la correlación entre la tasa de respuesta y la tasa de recompensa controla la conducta dirigida a metas. Luego presenta la versión actual de la teoría, en la que este **sistema de correlación de tasas** funciona junto a un **sistema de hábitos** aprendido mediante un algoritmo de aprendizaje por refuerzo basado en la contigüidad entre respuestas y recompensas, como se desarrolla en nuestra [teoría de las acciones y los hábitos](../2026-12-nota-teoria-acciones-habitos/index.html).
'''),
            ('Por qué es importante', '''
Muchas teorías explican los hábitos, pero pocas explican qué hace que una acción sea dirigida a metas. La teoría de correlación de tasas ofrece una respuesta concreta y comprobable, y da cuenta de hallazgos como el mayor control dirigido a metas en programas de razón que en programas de intervalo. Desde entonces hemos puesto a prueba sus predicciones en humanos, por ejemplo en [la correlación de tasas en la conducta instrumental humana](../2026-12-nota-correlacion-tasas-humanos/index.html) y en experimentos sobre [recompensas demoradas](../2026-12-nota-recompensas-demoradas/index.html).
'''),
        ]),
    diagram=dict(
        en=[dict(k='Rate correlation', t='More acting, more reward?', l='Response rate and reward rate compared over time.'),
            dict(k='Goal-directed', t='Strong correlation', l='Frequent actions, sensitive to the value of the outcome.', hl=True),
            dict(k='Habit system', t='Contiguity and reinforcement learning', l='Builds up with training, insensitive to outcome value.', tone='warm')],
        es=[dict(k='Correlación de tasas', t='¿Más acción, más recompensa?', l='Se comparan en el tiempo la tasa de respuesta y la de recompensa.'),
            dict(k='Dirigida a metas', t='Correlación fuerte', l='Acciones frecuentes y sensibles al valor de la consecuencia.', hl=True),
            dict(k='Sistema de hábitos', t='Contigüidad y aprendizaje por refuerzo', l='Crece con el entrenamiento, insensible al valor de la consecuencia.', tone='warm')]),
),
]
