# Paper notes, batch 2: learning theory, Pavlovian conditioning, attention and reward learning.

NOTES = [
# ---------------------------------------------------------------------------
dict(
    slug_en='2026-12-paper-rescorla-wagner', slug_es='2026-12-nota-rescorla-wagner',
    match='Why is the Rescorla-Wagner model so influential?',
    authors='Soto, F. A., Vogel, E. H., Uribe-Bahamonde, Y. E., & Pérez, O. D.', year=2023,
    title='Why is the Rescorla-Wagner model so influential?',
    venue='Neurobiology of Learning and Memory, 204, 107794', doi='10.1016/j.nlm.2023.107794',
    en=dict(
        title='Why one simple learning rule shaped half a century of science',
        desc='Paper note on Soto, Vogel, Uribe-Bahamonde & Pérez (2023), Neurobiology of Learning and Memory. A review of why the Rescorla-Wagner model became so influential despite its known limitations.',
        cats=['Learning theory', 'Review'],
        sig='The Rescorla-Wagner model, published in 1972, still underpins research on learning in psychology, neuroscience and artificial intelligence, even though it is computationally close to its predecessors and its shortcomings are well known. We argue that its influence comes from the search for general-process theories of learning, which produced a model that could be applied to a remarkable range of problems.',
        caption='The core idea of the model and its reach.',
        sections=[
            ('The model, in plain words', '''
The Rescorla-Wagner model says that we learn from **surprise**. On each occasion, we compare what we expected with what actually happened. The difference, called the **prediction error**, drives learning: if the outcome was better or worse than expected, our expectation is adjusted in that direction, and when several cues are present they share the same error. When nothing surprising happens, nothing new is learned.
'''),
            ('@diagram', ''),
            ('What the review argues', '''
We discuss the theoretical and empirical background of the model, its connections with later developments across Marr's levels of analysis (from what a learner is trying to compute, to the algorithm it uses, to how this might be implemented in the brain), and the broad variety of research it has guided. Our central argument is that the model's influence does not come from its novelty or its accuracy, but from learning researchers' constant search for **general-process theories**: simple principles meant to apply across species, tasks and stimuli.
'''),
            ('Why this is important', '''
Prediction errors are now central to the study of dopamine, to reinforcement learning in machines, and to computational psychiatry. Understanding why a simple model travelled so far helps explain what makes a scientific theory useful: not that it is right about everything, but that it is precise, general and easy to build upon. The same prediction-error rule is the engine of the habit system in our [theory of actions and habits](../2026-12-paper-theory-actions-habits/index.html).
'''),
        ]),
    es=dict(
        title='Por qué una regla de aprendizaje simple marcó medio siglo de ciencia',
        desc='Nota sobre Soto, Vogel, Uribe-Bahamonde y Pérez (2023), Neurobiology of Learning and Memory. Una revisión de por qué el modelo de Rescorla-Wagner llegó a ser tan influyente pese a sus limitaciones conocidas.',
        cats=['Teoría del aprendizaje', 'Revisión'],
        sig='El modelo de Rescorla-Wagner, publicado en 1972, sigue sustentando la investigación sobre aprendizaje en psicología, neurociencia e inteligencia artificial, aunque computacionalmente es cercano a sus predecesores y sus limitaciones son bien conocidas. Argumentamos que su influencia proviene de la búsqueda de teorías de procesos generales del aprendizaje, que produjo un modelo aplicable a una gama notable de problemas.',
        caption='La idea central del modelo y su alcance.',
        sections=[
            ('El modelo, en simple', '''
El modelo de Rescorla-Wagner dice que aprendemos de la **sorpresa**. En cada ocasión comparamos lo que esperábamos con lo que realmente ocurrió. La diferencia, llamada **error de predicción**, impulsa el aprendizaje: si el resultado fue mejor o peor de lo esperado, la expectativa se ajusta en esa dirección, y cuando hay varias claves presentes comparten el mismo error. Cuando no ocurre nada sorprendente, no se aprende nada nuevo.
'''),
            ('@diagram', ''),
            ('Qué argumenta la revisión', '''
Discutimos los antecedentes teóricos y empíricos del modelo, sus conexiones con desarrollos posteriores a lo largo de los niveles de análisis de Marr (desde qué intenta calcular quien aprende, al algoritmo que usa, hasta cómo podría implementarse en el cerebro), y la gran variedad de investigación que ha guiado. Nuestro argumento central es que la influencia del modelo no proviene de su novedad ni de su exactitud, sino de la búsqueda constante de **teorías de procesos generales**: principios simples que se aplican a distintas especies, tareas y estímulos.
'''),
            ('Por qué es importante', '''
Los errores de predicción son hoy centrales en el estudio de la dopamina, en el aprendizaje por refuerzo de las máquinas y en la psiquiatría computacional. Entender por qué un modelo simple llegó tan lejos ayuda a explicar qué hace útil a una teoría científica: no que acierte en todo, sino que sea precisa, general y fácil de extender. La misma regla de error de predicción es el motor del sistema de hábitos en nuestra [teoría de las acciones y los hábitos](../2026-12-nota-teoria-acciones-habitos/index.html).
'''),
        ]),
    diagram=dict(
        en=[dict(k='Expectation', t='What I predicted', l='Based on the cues present.'),
            dict(k='Outcome', t='What actually happened', l='Better, worse or as expected.'),
            dict(k='Prediction error', t='Surprise drives learning', l='Expectations move in proportion to the error, shared among the cues present.', tone='warm'),
            dict(k='Reach', t='Psychology, neuroscience, AI', l='Dopamine signals, reinforcement learning, computational psychiatry.', hl=True)],
        es=[dict(k='Expectativa', t='Lo que predije', l='A partir de las claves presentes.'),
            dict(k='Resultado', t='Lo que ocurrió', l='Mejor, peor o como se esperaba.'),
            dict(k='Error de predicción', t='La sorpresa impulsa el aprendizaje', l='Las expectativas cambian según el error, compartido entre las claves presentes.', tone='warm'),
            dict(k='Alcance', t='Psicología, neurociencia, IA', l='Señales de dopamina, aprendizaje por refuerzo, psiquiatría computacional.', hl=True)]),
),
# ---------------------------------------------------------------------------
dict(
    slug_en='2026-12-paper-sub-sampling-cues', slug_es='2026-12-nota-submuestreo-claves',
    match='Sub-sampling of cues in associative learning',
    authors='Pérez, O. D., Vogel, E. H., Narasiwodeyar, S., & Soto, F. A.', year=2022,
    title='Sub-sampling of cues in associative learning',
    venue='Learning & Memory, 29, 160-170', doi='10.1101/713420',
    en=dict(
        title='When two good signals do not add up: attending to one cue at a time',
        desc='Paper note on Pérez, Vogel, Narasiwodeyar & Soto (2022), Learning & Memory. Summation disappears when people sample only the most salient cue, and a formal sub-sampling rule explains it.',
        cats=['Learning theory', 'Attention'],
        sig='If two signals each predict an outcome, people usually expect even more when both appear together, an effect called summation. We show that summation can vanish, not because people process the pair as a whole, but because they attend to only the most salient cue on each occasion. We propose a formal sub-sampling rule for situations where stimuli are hard to tell apart.',
        caption='Schematic of the sub-sampling idea.',
        sections=[
            ('The question, in plain words', '''
Theories of learning disagree on whether we process stimuli as separate elements or as whole configurations. A key test is **summation**: when two cues that each predict an outcome are presented together, an elemental learner expects a larger outcome. In animals, summation appears with dissimilar cues and disappears with similar ones, which has been taken as evidence for configural processing. In humans, however, summation is robust and largely unaffected by similarity.
'''),
            ('@diagram', ''),
            ('What we did and found', '''
In three experiments on human predictive learning, we added partially reinforced cues to the cues being summed, both in training and at test.

- Summation was **obliterated**, but only when the partially reinforced cues were **similar** to the reinforced cues (Experiment 1).
- The effect seemed to depend on participants **sampling only the most salient cue on each trial**, in a sequential visual search (Experiments 2a and 2b).
'''),
            ('Why this is important', '''
Instead of attributing a lack of summation to configural processing, we offer a formal **sub-sampling rule**: when stimuli are hard to parse from each other, learners may sample a subset of them and learn only about what they attended to. This links associative learning to attention and visual search, a theme that runs through our later work on attentional habits.
'''),
        ]),
    es=dict(
        title='Cuando dos buenas señales no se suman: atender a una clave a la vez',
        desc='Nota sobre Pérez, Vogel, Narasiwodeyar y Soto (2022), Learning & Memory. La sumación desaparece cuando las personas muestrean solo la clave más saliente, y una regla formal de submuestreo lo explica.',
        cats=['Teoría del aprendizaje', 'Atención'],
        sig='Si dos señales predicen cada una un resultado, las personas suelen esperar aún más cuando aparecen juntas, un efecto llamado sumación. Mostramos que la sumación puede desaparecer, no porque las personas procesen el par como un todo, sino porque atienden solo a la clave más saliente en cada ocasión. Proponemos una regla formal de submuestreo para situaciones en que los estímulos son difíciles de distinguir.',
        caption='Esquema de la idea de submuestreo.',
        sections=[
            ('La pregunta, en simple', '''
Las teorías del aprendizaje discrepan sobre si procesamos los estímulos como elementos separados o como configuraciones completas. Una prueba clave es la **sumación**: cuando dos claves que predicen cada una un resultado se presentan juntas, un aprendiz elemental espera un resultado mayor. En animales, la sumación aparece con claves distintas y desaparece con claves similares, lo que se ha tomado como evidencia de procesamiento configural. En humanos, en cambio, la sumación es robusta y casi no se ve afectada por la similitud.
'''),
            ('@diagram', ''),
            ('Qué hicimos y encontramos', '''
En tres experimentos de aprendizaje predictivo en humanos agregamos claves parcialmente reforzadas a las claves que se sumaban, tanto en el entrenamiento como en la prueba.

- La sumación **desapareció**, pero solo cuando las claves parcialmente reforzadas eran **similares** a las claves reforzadas (Experimento 1).
- El efecto parecía depender de que los participantes **muestrearan solo la clave más saliente en cada ensayo**, en una búsqueda visual secuencial (Experimentos 2a y 2b).
'''),
            ('Por qué es importante', '''
En lugar de atribuir la falta de sumación al procesamiento configural, ofrecemos una **regla formal de submuestreo**: cuando los estímulos son difíciles de separar, quien aprende puede muestrear un subconjunto de ellos y aprender solo sobre aquello a lo que atendió. Esto vincula el aprendizaje asociativo con la atención y la búsqueda visual, un tema que recorre nuestro trabajo posterior sobre hábitos atencionales.
'''),
        ]),
    diagram=dict(
        en=[dict(k='Summation', t='A predicts, B predicts, AB predicts more', l='Robust in humans, even with similar cues.'),
            dict(k='Manipulation', t='Add similar, partially reinforced cues', l='Added to the summands in training and at test.', tone='warm'),
            dict(k='Sub-sampling', t='Only the most salient cue is sampled', l='Summation disappears without assuming configural processing.', hl=True)],
        es=[dict(k='Sumación', t='A predice, B predice, AB predice más', l='Robusta en humanos, incluso con claves similares.'),
            dict(k='Manipulación', t='Agregar claves similares parcialmente reforzadas', l='Junto a los sumandos en el entrenamiento y en la prueba.', tone='warm'),
            dict(k='Submuestreo', t='Solo se muestrea la clave más saliente', l='La sumación desaparece sin suponer procesamiento configural.', hl=True)]),
),
# ---------------------------------------------------------------------------
dict(
    slug_en='2026-12-paper-summation-similarity', slug_es='2026-12-nota-sumacion-similitud',
    match='Exploring the effect of stimulus similarity on the summation effect in causal learning',
    authors='Pérez, O. D., San Martín, R., & Soto, F. A.', year=2018,
    title='Exploring the effect of stimulus similarity on the summation effect in causal learning',
    venue='Experimental Psychology, 65(4), 183', doi='10.1027/1618-3169/a000406',
    en=dict(
        title='Similarity does not stop causes from adding up',
        desc='Paper note on Pérez, San Martín & Soto (2018), Experimental Psychology. Contrary to similarity-based models, summation in causal learning was strong whatever the similarity of the cues, but it shrank when the causal independence of the cues was put in doubt.',
        cats=['Learning theory', 'Causal learning'],
        sig='Several learning models predict that two causes should add up less when they look alike. Across many ways of manipulating similarity, we found strong summation regardless. What did reduce summation was questioning whether the causes act independently, a pattern better explained by rational approaches to causal learning.',
        caption='Schematic of the main result.',
        sections=[
            ('The question, in plain words', '''
If a red light predicts an outcome and a green light also predicts it, what should you expect when both are on? Many people expect a bigger outcome: the two causes "sum". Similarity-based learning models predict that this summation should be weaker when the two cues are similar, because similar cues are processed more as a single configuration.
'''),
            ('@diagram', ''),
            ('What we did and found', '''
Participants saw two visual cues that separately predicted a common outcome and were then asked what the compound of both would predict. We varied similarity between groups through changes in shape, spatial position, colour, configuration and rotation.

- Summation was **similar and strong across all manipulations of similarity**.
- Summation was **reduced by manipulations that questioned the causal independence of the cues**, and this reduction did not depend on similarity.
'''),
            ('Why this is important', '''
These results are a problem for similarity-based models of learning and fit better with rational approaches, in which people reason about how causes combine. They also set the stage for our later [sub-sampling work](../2026-12-paper-sub-sampling-cues/index.html), which identified a different, attention-based route by which summation can disappear.
'''),
        ]),
    es=dict(
        title='La similitud no impide que las causas se sumen',
        desc='Nota sobre Pérez, San Martín y Soto (2018), Experimental Psychology. Contra los modelos basados en similitud, la sumación en aprendizaje causal fue fuerte cualquiera fuera la similitud de las claves, pero se redujo cuando se puso en duda la independencia causal de las claves.',
        cats=['Teoría del aprendizaje', 'Aprendizaje causal'],
        sig='Varios modelos de aprendizaje predicen que dos causas deberían sumarse menos cuando se parecen. Con muchas formas de manipular la similitud, encontramos una sumación fuerte de todos modos. Lo que sí redujo la sumación fue cuestionar si las causas actúan de forma independiente, un patrón que explican mejor los enfoques racionales del aprendizaje causal.',
        caption='Esquema del resultado principal.',
        sections=[
            ('La pregunta, en simple', '''
Si una luz roja predice un resultado y una luz verde también lo predice, ¿qué deberías esperar cuando ambas están encendidas? Muchas personas esperan un resultado mayor: las dos causas "se suman". Los modelos de aprendizaje basados en similitud predicen que esta sumación debería ser más débil cuando las claves se parecen, porque las claves similares se procesan más como una sola configuración.
'''),
            ('@diagram', ''),
            ('Qué hicimos y encontramos', '''
Los participantes veían dos claves visuales que por separado predecían un mismo resultado y luego se les preguntaba qué predeciría el compuesto de ambas. Variamos la similitud entre grupos mediante cambios de forma, posición espacial, color, configuración y rotación.

- La sumación fue **similar y fuerte en todas las manipulaciones de similitud**.
- La sumación **se redujo con manipulaciones que cuestionaban la independencia causal de las claves**, y esa reducción no dependió de la similitud.
'''),
            ('Por qué es importante', '''
Estos resultados son un problema para los modelos de aprendizaje basados en similitud y se ajustan mejor a los enfoques racionales, en que las personas razonan sobre cómo se combinan las causas. También prepararon el terreno para nuestro posterior [trabajo de submuestreo](../2026-12-nota-submuestreo-claves/index.html), que identificó otra vía, basada en la atención, por la que la sumación puede desaparecer.
'''),
        ]),
    diagram=dict(
        en=[dict(k='Training', t='Cue A → outcome, cue B → outcome', l='The two cues predict the same outcome separately.'),
            dict(k='Similarity varied', t='Shape, position, colour, configuration, rotation', l='Similarity-based models predict less summation for similar cues.', tone='warm'),
            dict(k='Result', t='Strong summation regardless', l='Only doubts about the causes being independent reduced it.', hl=True)],
        es=[dict(k='Entrenamiento', t='Clave A → resultado, clave B → resultado', l='Las dos claves predicen el mismo resultado por separado.'),
            dict(k='Similitud variada', t='Forma, posición, color, configuración, rotación', l='Los modelos de similitud predicen menos sumación con claves similares.', tone='warm'),
            dict(k='Resultado', t='Sumación fuerte de todos modos', l='Solo las dudas sobre la independencia de las causas la redujeron.', hl=True)]),
),
# ---------------------------------------------------------------------------
dict(
    slug_en='2026-12-paper-higher-order-occasion-setting', slug_es='2026-12-nota-ocasion-segundo-orden',
    match='Ambiguity Drives Higher-Order Pavlovian Learning',
    authors='Zbozinek, T. D., Pérez, O. D., Wise, T., Fanselow, M., & Mobbs, D.', year=2022,
    title='Ambiguity Drives Higher-Order Pavlovian Learning',
    venue='PLOS Computational Biology', doi='10.31234/osf.io/t2x8r',
    en=dict(
        title='Learning which signals tell you when other signals matter',
        desc='Paper note on Zbozinek, Pérez, Wise, Fanselow & Mobbs (2022), PLOS Computational Biology. People can learn second-order occasion setting, and a new computational model treats ambiguity as the trigger for this higher-order learning.',
        cats=['Pavlovian learning', 'Computational modeling'],
        sig='In real life, whether a cue predicts something often depends on the situation, and sometimes even the situational cues are ambiguous. In two preregistered studies, we show that people can learn these layered, second-order relationships, and we developed the first computational model that predicts direct associations, first-order and second-order occasion setting, with stimulus ambiguity as the mechanism that engages higher-order learning.',
        caption='Levels of Pavlovian learning.',
        sections=[
            ('The question, in plain words', '''
An **occasion setter** is a stimulus that tells you whether another stimulus will be followed by an outcome. A barking dog may be a warning on a dark street and harmless in a park: the setting disambiguates the bark. But what happens when the occasion setter itself is ambiguous, and only sometimes signals whether another stimulus will be reinforced? Very little was known about how people learn in that situation.
'''),
            ('@diagram', ''),
            ('What we did and found', '''
In two preregistered studies with humans, we tested higher-order Pavlovian occasion setting and fitted a new computational model that covers direct associations, first-order occasion setting and second-order occasion setting. Both the behavior and the modeling indicated that **second-order occasion setting was learned**: occasion-setting properties transferred when expected and failed to transfer when expected, and the second-order model fit better than the alternatives.
'''),
            ('Why this is important', '''
This is a controlled look at some of the most complex forms of associative learning. Because Pavlovian learning is involved in conditions such as anxiety disorders and substance use, understanding how people learn when and where cues matter could eventually inform treatments, for example by explaining why fear learned in one context comes back in another.
'''),
        ]),
    es=dict(
        title='Aprender qué señales indican cuándo importan otras señales',
        desc='Nota sobre Zbozinek, Pérez, Wise, Fanselow y Mobbs (2022), PLOS Computational Biology. Las personas pueden aprender el establecimiento de la ocasión de segundo orden, y un nuevo modelo computacional trata la ambigüedad como el gatillo de este aprendizaje de orden superior.',
        cats=['Aprendizaje pavloviano', 'Modelamiento computacional'],
        sig='En la vida real, que una clave prediga algo suele depender de la situación, y a veces incluso las claves situacionales son ambiguas. En dos estudios preregistrados mostramos que las personas pueden aprender estas relaciones en capas, de segundo orden, y desarrollamos el primer modelo computacional que predice asociaciones directas y establecimiento de la ocasión de primer y segundo orden, con la ambigüedad de los estímulos como el mecanismo que activa el aprendizaje de orden superior.',
        caption='Niveles del aprendizaje pavloviano.',
        sections=[
            ('La pregunta, en simple', '''
Un **establecedor de la ocasión** es un estímulo que indica si otro estímulo será seguido por un resultado. El ladrido de un perro puede ser una advertencia en una calle oscura e inofensivo en un parque: el entorno desambigua el ladrido. Pero ¿qué pasa cuando el propio establecedor de la ocasión es ambiguo, y solo a veces indica si otro estímulo será reforzado? Se sabía muy poco sobre cómo aprenden las personas en esa situación.
'''),
            ('@diagram', ''),
            ('Qué hicimos y encontramos', '''
En dos estudios preregistrados con humanos pusimos a prueba el establecimiento de la ocasión pavloviano de orden superior y ajustamos un nuevo modelo computacional que abarca asociaciones directas, establecimiento de la ocasión de primer orden y de segundo orden. Tanto la conducta como el modelamiento indicaron que **se aprendió el establecimiento de la ocasión de segundo orden**: las propiedades de establecimiento de la ocasión se transfirieron cuando se esperaba y no se transfirieron cuando se esperaba, y el modelo de segundo orden se ajustó mejor que las alternativas.
'''),
            ('Por qué es importante', '''
Es una mirada controlada a algunas de las formas más complejas de aprendizaje asociativo. Como el aprendizaje pavloviano está involucrado en condiciones como los trastornos de ansiedad y el consumo de sustancias, entender cómo aprendemos cuándo y dónde importan las claves podría eventualmente orientar tratamientos, por ejemplo al explicar por qué un miedo aprendido en un contexto reaparece en otro.
'''),
        ]),
    diagram=dict(
        en=[dict(k='Direct association', t='Cue → outcome', l='A cue simply predicts the outcome.'),
            dict(k='1st-order occasion setting', t='Context says whether the cue counts', l='A setter disambiguates an ambiguous cue.'),
            dict(k='2nd-order occasion setting', t='Another setter says whether the setter counts', l='Learned when the first-order setter is itself ambiguous.', hl=True)],
        es=[dict(k='Asociación directa', t='Clave → resultado', l='Una clave simplemente predice el resultado.'),
            dict(k='Ocasión de 1er orden', t='El contexto indica si la clave vale', l='Un establecedor desambigua una clave ambigua.'),
            dict(k='Ocasión de 2º orden', t='Otro establecedor indica si el establecedor vale', l='Se aprende cuando el establecedor de primer orden es ambiguo.', hl=True)]),
),
# ---------------------------------------------------------------------------
dict(
    slug_en='2026-12-paper-occasion-setting-anxiety', slug_es='2026-12-nota-ocasion-ansiedad',
    match='Pavlovian occasion setting in human fear and appetitive conditioning: Effects of trait anxiety and trait depression',
    authors='Zbozinek, T. D., Wise, T., Pérez, O. D., Qi, S., Fanselow, M. S., & Mobbs, D.', year=2021,
    title='Pavlovian occasion setting in human fear and appetitive conditioning: Effects of trait anxiety and trait depression',
    venue='Behaviour Research and Therapy, 147, 103986', doi='10.1016/j.brat.2021.103986',
    en=dict(
        title='Context, fear and reward: occasion setting in anxiety and depression',
        desc='Paper note on Zbozinek, Wise, Pérez, Qi, Fanselow & Mobbs (2021), Behaviour Research and Therapy. People learn occasion setting for both shocks and money, and trait anxiety and depression shape what they expect.',
        cats=['Pavlovian learning', 'Mental health'],
        sig='Whether a cue signals danger or reward often depends on other cues around it. We show that people learn these hierarchical relations for both electric shocks and monetary rewards, and that traits linked to anxiety and depression change how they respond: more fear of occasion-setting compounds in anxious individuals, and lower reward expectations in depressed ones.',
        caption='Schematic of the design and findings.',
        sections=[
            ('The question, in plain words', '''
Contexts and discrete stimuli can control whether another stimulus predicts an outcome; this is called **occasion setting**. It is central to how we learn that the same signal can mean different things in different situations. We asked whether people learn occasion setting in both fear (shock) and appetitive (money) conditioning, and whether trait anxiety and trait depression affect it.
'''),
            ('@diagram', ''),
            ('What we found', '''
- Participants **learned which stimuli predicted the shock and the monetary reward**.
- The stimuli trained as occasion setters had **little to no effect on simple cues** on their own, the signature of genuine occasion setting.
- In fear conditioning, **trait anxiety was associated with more fear** of occasion setter and conditional stimulus compounds.
- In appetitive conditioning, **trait depression was associated with lower reward expectations** for the negative occasion-setting compound, and with transfer of the negative occasion setter to a simple reinforced cue.
'''),
            ('Why this is important', '''
These results suggest that clinically anxious people may show enhanced fear of situations defined by combinations of cues, and that clinically depressed people may expect less reward when a negative occasion setter is involved. Mapping these differences in learning is a step towards understanding, and eventually treating, how anxiety and depression distort expectations.
'''),
        ]),
    es=dict(
        title='Contexto, miedo y recompensa: el establecimiento de la ocasión en la ansiedad y la depresión',
        desc='Nota sobre Zbozinek, Wise, Pérez, Qi, Fanselow y Mobbs (2021), Behaviour Research and Therapy. Las personas aprenden el establecimiento de la ocasión tanto con shocks como con dinero, y los rasgos de ansiedad y depresión moldean lo que esperan.',
        cats=['Aprendizaje pavloviano', 'Salud mental'],
        sig='Que una clave señale peligro o recompensa suele depender de otras claves a su alrededor. Mostramos que las personas aprenden estas relaciones jerárquicas tanto para shocks eléctricos como para recompensas monetarias, y que los rasgos asociados a la ansiedad y la depresión cambian su respuesta: más miedo ante compuestos de establecimiento de la ocasión en personas ansiosas, y menores expectativas de recompensa en personas deprimidas.',
        caption='Esquema del diseño y los hallazgos.',
        sections=[
            ('La pregunta, en simple', '''
Los contextos y los estímulos discretos pueden controlar si otro estímulo predice un resultado; a esto se le llama **establecimiento de la ocasión**. Es central para aprender que una misma señal puede significar cosas distintas en situaciones distintas. Nos preguntamos si las personas aprenden el establecimiento de la ocasión tanto en el condicionamiento de miedo (shock) como en el apetitivo (dinero), y si los rasgos de ansiedad y depresión lo afectan.
'''),
            ('@diagram', ''),
            ('Qué encontramos', '''
- Los participantes **aprendieron qué estímulos predecían el shock y la recompensa monetaria**.
- Los estímulos entrenados como establecedores de la ocasión tuvieron **poco o ningún efecto sobre claves simples** por sí solas, el sello de un verdadero establecimiento de la ocasión.
- En el condicionamiento de miedo, **la ansiedad rasgo se asoció a más miedo** ante compuestos de establecedor y estímulo condicionado.
- En el condicionamiento apetitivo, **la depresión rasgo se asoció a menores expectativas de recompensa** para el compuesto de establecimiento negativo, y a la transferencia del establecedor negativo a una clave simple reforzada.
'''),
            ('Por qué es importante', '''
Estos resultados sugieren que las personas con ansiedad clínica podrían mostrar un miedo aumentado ante situaciones definidas por combinaciones de claves, y que las personas con depresión clínica podrían esperar menos recompensa cuando hay un establecedor negativo involucrado. Mapear estas diferencias de aprendizaje es un paso para entender, y eventualmente tratar, cómo la ansiedad y la depresión distorsionan las expectativas.
'''),
        ]),
    diagram=dict(
        en=[dict(k='Fear conditioning', t='Cues predict an electric shock', l='Feature-positive and feature-negative discriminations.', tone='warm'),
            dict(k='Appetitive conditioning', t='Cues predict a monetary reward', l='The same logic with money instead of shock.'),
            dict(k='Traits', t='Anxiety and depression shape expectations', l='More fear of compounds with anxiety; lower reward expectations with depression.', hl=True)],
        es=[dict(k='Condicionamiento de miedo', t='Las claves predicen un shock eléctrico', l='Discriminaciones de rasgo positivo y negativo.', tone='warm'),
            dict(k='Condicionamiento apetitivo', t='Las claves predicen una recompensa monetaria', l='La misma lógica con dinero en vez de shock.'),
            dict(k='Rasgos', t='La ansiedad y la depresión moldean las expectativas', l='Más miedo ante compuestos con ansiedad; menores expectativas de recompensa con depresión.', hl=True)]),
),
# ---------------------------------------------------------------------------
dict(
    slug_en='2026-12-paper-occasion-setter-salience', slug_es='2026-12-nota-saliencia-establecedor',
    match='Low occasion setter salience results in learning conditional stimulus partial reinforcement instead of occasion setting',
    authors='Barnes-Horowitz, N. M., Pérez, O. D., Chalkia, A., Craske, M. G., Bois, J., & Zbozinek, T. D.', year=2025,
    title='Low occasion setter salience results in learning conditional stimulus partial reinforcement instead of occasion setting',
    venue='Journal of the Experimental Analysis of Behavior, 123(3), 497-513', doi='10.1002/jeab.70014',
    en=dict(
        title='If the context is hard to notice, people learn that the signal is unreliable',
        desc='Paper note on Barnes-Horowitz, Pérez, Chalkia, Craske, Bois & Zbozinek (2025), JEAB. A salient occasion setter is learned as such; a faint one is not, and the cue is learned as partially reinforced instead.',
        cats=['Pavlovian learning'],
        sig='When a signal only sometimes predicts an outcome, we may look for another cue that tells us when it does. We show that this depends on how noticeable that other cue is. If it is salient, people learn it as an occasion setter. If it is faint, they instead learn that the signal itself is unreliable, which changes how quickly that learning can later be undone.',
        caption='Two ways of learning from an inconsistent cue.',
        sections=[
            ('The question, in plain words', '''
In real life, whether a cue predicts an outcome often depends on situational factors called **occasion setters**. These are often less salient than the cue itself. Starting from the idea that an inconsistently reinforced cue prompts us to search for something that disambiguates it, we asked what happens when that disambiguating cue is hard to notice.
'''),
            ('@diagram', ''),
            ('What we did and found', '''
In two conditioning experiments, we varied the salience of the occasion setter. We measured learning through extinction rate (partial reinforcement makes extinction slower than continuous reinforcement) and through self-reported knowledge of the stimuli.

- Experiment 1 gave mixed results: **no effect of salience on extinction rate**, but self-reported learning supported the hypothesis.
- Experiment 2, designed specifically to test extinction rate, **supported the hypothesis**.
'''),
            ('Why this is important', '''
The findings suggest that if a salient occasion setter is found, occasion setting is learned; otherwise, people learn that the cue is partially reinforced. This matters for exposure-based therapies: what a person has learned about a feared cue, and therefore how easily that fear can be extinguished, may depend on whether they noticed the contextual cues present during learning.
'''),
        ]),
    es=dict(
        title='Si el contexto es difícil de notar, las personas aprenden que la señal es poco confiable',
        desc='Nota sobre Barnes-Horowitz, Pérez, Chalkia, Craske, Bois y Zbozinek (2025), JEAB. Un establecedor de la ocasión saliente se aprende como tal; uno tenue no, y la clave se aprende en cambio como parcialmente reforzada.',
        cats=['Aprendizaje pavloviano'],
        sig='Cuando una señal solo a veces predice un resultado, podemos buscar otra clave que nos diga cuándo lo hace. Mostramos que esto depende de cuán notoria sea esa otra clave. Si es saliente, las personas la aprenden como establecedor de la ocasión. Si es tenue, aprenden en cambio que la propia señal es poco confiable, lo que cambia la rapidez con que ese aprendizaje puede deshacerse después.',
        caption='Dos formas de aprender de una clave inconsistente.',
        sections=[
            ('La pregunta, en simple', '''
En la vida real, que una clave prediga un resultado suele depender de factores situacionales llamados **establecedores de la ocasión**. Estos suelen ser menos salientes que la clave misma. Partiendo de la idea de que una clave reforzada de forma inconsistente nos lleva a buscar algo que la desambigüe, nos preguntamos qué pasa cuando esa clave desambiguadora es difícil de notar.
'''),
            ('@diagram', ''),
            ('Qué hicimos y encontramos', '''
En dos experimentos de condicionamiento variamos la saliencia del establecedor de la ocasión. Medimos el aprendizaje mediante la tasa de extinción (el reforzamiento parcial hace más lenta la extinción que el reforzamiento continuo) y mediante el conocimiento autorreportado de los estímulos.

- El Experimento 1 dio resultados mixtos: **sin efecto de la saliencia sobre la tasa de extinción**, pero el aprendizaje autorreportado respaldó la hipótesis.
- El Experimento 2, diseñado específicamente para medir la tasa de extinción, **respaldó la hipótesis**.
'''),
            ('Por qué es importante', '''
Los hallazgos sugieren que si se encuentra un establecedor de la ocasión saliente, se aprende el establecimiento de la ocasión; de lo contrario, las personas aprenden que la clave está parcialmente reforzada. Esto es relevante para las terapias basadas en exposición: lo que una persona aprendió sobre una clave temida, y por lo tanto cuán fácil es extinguir ese miedo, puede depender de si notó las claves contextuales presentes durante el aprendizaje.
'''),
        ]),
    diagram=dict(
        en=[dict(k='Starting point', t='A cue only sometimes predicts the outcome', l='People search for something that tells them when.'),
            dict(k='Salient setter', t='Occasion setting is learned', l='Faster extinction of the cue later on.'),
            dict(k='Faint setter', t='Partial reinforcement is learned', l='The cue itself is learned as unreliable, so extinction is slower.', hl=True, tone='warm')],
        es=[dict(k='Punto de partida', t='Una clave solo a veces predice el resultado', l='Las personas buscan algo que les indique cuándo.'),
            dict(k='Establecedor saliente', t='Se aprende el establecimiento de la ocasión', l='Extinción más rápida de la clave después.'),
            dict(k='Establecedor tenue', t='Se aprende el reforzamiento parcial', l='La clave misma se aprende como poco confiable, y la extinción es más lenta.', hl=True, tone='warm')]),
),
# ---------------------------------------------------------------------------
dict(
    slug_en='2026-12-paper-confirmation-bias', slug_es='2026-12-nota-sesgo-confirmacion',
    match='Confirmation bias optimizes reward learning',
    authors='Tarantola, T. O., Folke, T., Boldt, A., Pérez, O. D., & De Martino, B.', year=2021,
    title='Confirmation bias optimizes reward learning',
    venue='bioRxiv', doi='10.1101/2021.02.27.433214',
    en=dict(
        title='Can confirmation bias be good for learning?',
        desc='Paper note on Tarantola, Folke, Boldt, Pérez & De Martino (2021), bioRxiv. People learn more from outcomes that confirm their choices, and simulations show this can maximize reward, as long as disconfirming feedback is not ignored.',
        cats=['Reward learning', 'Attention'],
        sig='Confirmation bias, overweighting information that agrees with what we chose, is usually seen as a flaw. Combining human data with millions of simulated agents, we show that a moderate version of this bias can actually maximize reward in noisy environments, provided that disconfirming feedback is not completely ignored. Visual attention, surprisingly, pointed the other way, towards missed opportunities.',
        caption='Schematic of the main findings.',
        sections=[
            ('The question, in plain words', '''
In simple reward-learning tasks, people learn more from outcomes that confirm their choice than from outcomes that contradict it. This asymmetry is a form of confirmation bias. We asked whether it might actually help learners by counteracting noise in their decisions and in the environment, and whether visual attention plays a role.
'''),
            ('@diagram', ''),
            ('What we found', '''
- Participants **learned significantly more from choice-confirming outcomes**.
- **Visual attention showed the opposite pattern**: people were most likely to look at "missed opportunities", which slightly dampened the bias.
- Several million simulated experiments showed the bias to be a **reward-maximizing strategy** compared with several alternatives, but **only if disconfirming feedback is not completely ignored**, a condition that visual attention may help to enforce.
'''),
            ('Why this is important', '''
Biases that look irrational in isolation can be useful given the noise and limits under which real learners operate. This work also shows how attention and learning can pull in different directions and balance each other, a theme that connects to our research on attention in decision making.
'''),
        ]),
    es=dict(
        title='¿Puede el sesgo de confirmación ser bueno para aprender?',
        desc='Nota sobre Tarantola, Folke, Boldt, Pérez y De Martino (2021), bioRxiv. Las personas aprenden más de los resultados que confirman sus elecciones, y las simulaciones muestran que esto puede maximizar la recompensa, siempre que no se ignore la retroalimentación que la contradice.',
        cats=['Aprendizaje de recompensas', 'Atención'],
        sig='El sesgo de confirmación, sobreponderar la información que coincide con lo que elegimos, suele verse como un defecto. Combinando datos humanos con millones de agentes simulados, mostramos que una versión moderada de este sesgo puede de hecho maximizar la recompensa en entornos ruidosos, siempre que la retroalimentación que contradice la elección no se ignore por completo. La atención visual, sorprendentemente, apuntó en la dirección contraria, hacia las oportunidades perdidas.',
        caption='Esquema de los hallazgos principales.',
        sections=[
            ('La pregunta, en simple', '''
En tareas simples de aprendizaje de recompensas, las personas aprenden más de los resultados que confirman su elección que de los que la contradicen. Esta asimetría es una forma de sesgo de confirmación. Nos preguntamos si podría ayudar a quien aprende al contrarrestar el ruido en sus decisiones y en el entorno, y si la atención visual cumple algún papel.
'''),
            ('@diagram', ''),
            ('Qué encontramos', '''
- Los participantes **aprendieron significativamente más de los resultados que confirmaban su elección**.
- **La atención visual mostró el patrón opuesto**: las personas tendían a mirar las "oportunidades perdidas", lo que atenuó levemente el sesgo.
- Varios millones de experimentos simulados mostraron que el sesgo es una **estrategia que maximiza la recompensa** frente a varias alternativas, pero **solo si la retroalimentación contraria no se ignora por completo**, una condición que la atención visual podría ayudar a asegurar.
'''),
            ('Por qué es importante', '''
Sesgos que parecen irracionales por separado pueden ser útiles dados el ruido y los límites bajo los que operan quienes aprenden en la realidad. Este trabajo también muestra cómo la atención y el aprendizaje pueden tirar en direcciones distintas y equilibrarse, un tema que conecta con nuestra investigación sobre la atención en la toma de decisiones.
'''),
        ]),
    diagram=dict(
        en=[dict(k='Learning', t='More from confirming outcomes', l='Asymmetric learning rates favour what agrees with the choice.', tone='warm'),
            dict(k='Attention', t='Eyes go to missed opportunities', l='Gaze shows the opposite pattern and dampens the bias.'),
            dict(k='Simulations', t='A moderate bias maximizes reward', l='But only if disconfirming feedback is not ignored.', hl=True)],
        es=[dict(k='Aprendizaje', t='Más de los resultados que confirman', l='Tasas de aprendizaje asimétricas favorecen lo que coincide con la elección.', tone='warm'),
            dict(k='Atención', t='La mirada va a las oportunidades perdidas', l='La mirada muestra el patrón opuesto y atenúa el sesgo.'),
            dict(k='Simulaciones', t='Un sesgo moderado maximiza la recompensa', l='Pero solo si no se ignora la retroalimentación contraria.', hl=True)]),
),
# ---------------------------------------------------------------------------
dict(
    slug_en='2026-12-paper-copying-strategies', slug_es='2026-12-nota-estrategias-copia',
    match='Action sequences, habits and attention in copying strategies',
    authors='Pérez, O. D.', year=2022,
    title='Action sequences, habits and attention in copying strategies',
    venue='Behavioral and Brain Sciences', doi='10.1017/S0140525X22001388',
    en=dict(
        title='Copying others: goals, habits and what we pay attention to',
        desc='Paper note on Pérez (2022), Behavioral and Brain Sciences. A commentary linking the bifocal stance theory of cultural learning to dual-system theories of goal-directed and habitual behavior.',
        cats=['Actions & Habits', 'Commentary'],
        sig='How does culture spread? The bifocal stance theory proposes that people copy others in two ways: by reproducing the goal of an action or by faithfully reproducing its steps. In this invited commentary, I argue that these strategies map onto the goal-directed and habitual systems, and that research on those systems can help explain when each kind of copying is used.',
        caption='Two copying strategies and the dual-system view.',
        sections=[
            ('The idea, in plain words', '''
When we learn from others, we can copy **what they were trying to achieve** or **exactly how they did it**, step by step, even when some steps seem unnecessary. The bifocal stance theory says people switch between these two copying strategies. This commentary, selected following the journal's call for commentaries, connects that theory to the distinction between goal-directed actions and habits.
'''),
            ('@diagram', ''),
            ('The argument', '''
The commentary makes two points. First, research on dual-system theories shows how attention to the **goals** versus the **steps** of a behavioral sequence can evolve with experience, as actions become organized into habitual sequences. Second, the **environment** can prompt one copying strategy or the other, much as stable environments favour habits.
'''),
            ('Why this is important', '''
Understanding how culture evolves is extremely difficult. Linking cultural learning to well-studied mechanisms of goal-directed and habitual control offers testable hypotheses about when people imitate faithfully and when they innovate, with implications for education, the spread of rituals and the transmission of skills.
'''),
        ]),
    es=dict(
        title='Copiar a otros: metas, hábitos y aquello a lo que atendemos',
        desc='Nota sobre Pérez (2022), Behavioral and Brain Sciences. Un comentario que vincula la teoría de la postura bifocal del aprendizaje cultural con las teorías de dos sistemas de la conducta dirigida a metas y habitual.',
        cats=['Acciones y hábitos', 'Comentario'],
        sig='¿Cómo se propaga la cultura? La teoría de la postura bifocal propone que las personas copian a otros de dos maneras: reproduciendo la meta de una acción o reproduciendo fielmente sus pasos. En este comentario invitado argumento que estas estrategias corresponden a los sistemas dirigido a metas y habitual, y que la investigación sobre esos sistemas puede ayudar a explicar cuándo se usa cada tipo de copia.',
        caption='Dos estrategias de copia y la mirada de dos sistemas.',
        sections=[
            ('La idea, en simple', '''
Cuando aprendemos de otros podemos copiar **lo que intentaban lograr** o **exactamente cómo lo hicieron**, paso a paso, aun cuando algunos pasos parezcan innecesarios. La teoría de la postura bifocal dice que las personas alternan entre estas dos estrategias de copia. Este comentario, seleccionado tras la convocatoria de comentarios de la revista, conecta esa teoría con la distinción entre acciones dirigidas a metas y hábitos.
'''),
            ('@diagram', ''),
            ('El argumento', '''
El comentario plantea dos puntos. Primero, la investigación sobre teorías de dos sistemas muestra cómo la atención a las **metas** versus a los **pasos** de una secuencia de conducta puede cambiar con la experiencia, a medida que las acciones se organizan en secuencias habituales. Segundo, el **entorno** puede inducir una u otra estrategia de copia, así como los entornos estables favorecen los hábitos.
'''),
            ('Por qué es importante', '''
Entender cómo evoluciona la cultura es extremadamente difícil. Vincular el aprendizaje cultural con mecanismos bien estudiados del control dirigido a metas y habitual ofrece hipótesis comprobables sobre cuándo las personas imitan fielmente y cuándo innovan, con implicancias para la educación, la difusión de rituales y la transmisión de habilidades.
'''),
        ]),
    diagram=dict(
        en=[dict(k='Goal copying', t='Reproduce what the model achieved', l='Linked to the goal-directed system.'),
            dict(k='Step copying', t='Reproduce exactly how it was done', l='Linked to habitual action sequences.', tone='warm'),
            dict(k='What decides', t='Attention and the environment', l='Attention to goals or steps, and environmental cues, prompt each strategy.', hl=True)],
        es=[dict(k='Copiar la meta', t='Reproducir lo que logró el modelo', l='Vinculado al sistema dirigido a metas.'),
            dict(k='Copiar los pasos', t='Reproducir exactamente cómo se hizo', l='Vinculado a las secuencias de acción habituales.', tone='warm'),
            dict(k='Qué decide', t='La atención y el entorno', l='La atención a metas o pasos, y las claves del entorno, inducen cada estrategia.', hl=True)]),
),
]
