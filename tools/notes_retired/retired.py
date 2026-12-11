# Notes taken off the site on 2026-12-11 (pre-2020, or Omar not first/senior author).
# Move a dict back into notes_data/ to restore it.

NOTES = [
# ---------------------------------------------------------------------------
dict(
    slug_en='2026-12-paper-ratio-interval-humans', slug_es='2026-12-nota-razon-intervalo-humanos',
    match='Human instrumental performance in ratio and interval contingencies: A challenge for associative theory',
    authors='Pérez, O. D., Aitken, M. R. F., Zhukovsky, P., Soto, F. A., Urcelay, G. P., & Dickinson, A.', year=2019,
    title='Human instrumental performance in ratio and interval contingencies: A challenge for associative theory',
    venue='Quarterly Journal of Experimental Psychology, 72(2), 311-321', doi='10.1080/17470218.2016.1265996',
    en=dict(
        title='Why do people prefer ratio schedules? Not for the reason we thought',
        desc='Paper note on Pérez et al. (2019), Quarterly Journal of Experimental Psychology. A schedule that removes the usual explanation still produced lower responding than a matched ratio schedule.',
        cats=['Actions & Habits'],
        sig='People and animals respond faster when each response has a chance of reward (ratio schedules) than when rewards become available over time (interval schedules), even with the same reward probability. The standard explanation was that interval schedules reward long pauses. We designed a schedule that rules that out, and the preference for ratio remained, challenging associative accounts that rely only on reward probability.',
        caption='Schematic of the design.',
        sections=[
            ('The question, in plain words', '''
Associative learning theories treat the probability of reinforcement as what determines responding. Yet responding is higher on variable ratio than on variable interval schedules with matched probabilities. The usual explanation is that interval schedules are more likely to reward a response after a long pause, which slows people down. We used a **regulated-probability interval (RPI)** schedule, which keeps the interval character but sets the probability of reward independently of how long one has paused.
'''),
            ('@diagram', ''),
            ('What we did and found', '''
Participants responded on a random ratio and on a matched RPI schedule, and then took a final choice test in which they distributed their responses between two similar schedules. Response rates did not differ during training, but in the **choice test people responded less on the RPI schedule** than on the ratio schedule.
'''),
            ('Why this is important', '''
The preference for ratio schedules cannot be explained by the reinforcement of long pauses. This questions the idea that the same associative processes underlie classical and instrumental conditioning, and points towards something like the correlation between response rate and reward rate, which later became the basis of our [theory of actions and habits](../2026-12-paper-theory-actions-habits/index.html).
'''),
        ]),
    es=dict(
        title='¿Por qué las personas prefieren los programas de razón? No por lo que creíamos',
        desc='Nota sobre Pérez et al. (2019), Quarterly Journal of Experimental Psychology. Un programa que elimina la explicación habitual igual produjo menos respuesta que un programa de razón equivalente.',
        cats=['Acciones y hábitos'],
        sig='Personas y animales responden más rápido cuando cada respuesta tiene una probabilidad de premio (programas de razón) que cuando las recompensas se habilitan con el tiempo (programas de intervalo), incluso con la misma probabilidad de recompensa. La explicación estándar era que los programas de intervalo premian las pausas largas. Diseñamos un programa que descarta esa explicación, y la preferencia por la razón se mantuvo, lo que desafía las explicaciones asociativas basadas solo en la probabilidad de recompensa.',
        caption='Esquema del diseño.',
        sections=[
            ('La pregunta, en simple', '''
Las teorías del aprendizaje asociativo consideran que la probabilidad de reforzamiento es lo que determina la respuesta. Sin embargo, la respuesta es mayor en programas de razón variable que de intervalo variable con probabilidades igualadas. La explicación habitual es que los programas de intervalo tienen más probabilidad de premiar una respuesta después de una pausa larga, lo que enlentece a las personas. Usamos un programa de **intervalo con probabilidad regulada (RPI)**, que mantiene el carácter de intervalo pero fija la probabilidad de recompensa independientemente de cuánto se haya pausado.
'''),
            ('@diagram', ''),
            ('Qué hicimos y encontramos', '''
Los participantes respondieron en un programa de razón aleatoria y en un programa RPI equivalente, y luego hicieron una prueba final de elección en que distribuían sus respuestas entre dos programas similares. Las tasas de respuesta no difirieron durante el entrenamiento, pero en la **prueba de elección las personas respondieron menos en el programa RPI** que en el de razón.
'''),
            ('Por qué es importante', '''
La preferencia por los programas de razón no se explica por el reforzamiento de pausas largas. Esto cuestiona la idea de que los mismos procesos asociativos subyacen al condicionamiento clásico y al instrumental, y apunta a algo como la correlación entre tasa de respuesta y tasa de recompensa, que luego se convirtió en la base de nuestra [teoría de las acciones y los hábitos](../2026-12-nota-teoria-acciones-habitos/index.html).
'''),
        ]),
    diagram=dict(
        en=[dict(k='Ratio schedule', t='Each response has a fixed chance of reward', l='The classic high-responding schedule.'),
            dict(k='RPI schedule', t='Interval schedule with regulated probability', l='Reward probability does not depend on how long you paused, removing the usual explanation.', tone='warm'),
            dict(k='Choice test', t='Less responding on RPI', l='Training rates were similar, but people favoured the ratio schedule when choosing.', hl=True)],
        es=[dict(k='Programa de razón', t='Cada respuesta tiene una probabilidad fija de premio', l='El programa clásico de alta respuesta.'),
            dict(k='Programa RPI', t='Intervalo con probabilidad regulada', l='La probabilidad de premio no depende de cuánto se pausó, lo que elimina la explicación habitual.', tone='warm'),
            dict(k='Prueba de elección', t='Menos respuesta en RPI', l='Las tasas en el entrenamiento fueron similares, pero al elegir las personas favorecieron la razón.', hl=True)]),
),
# ---------------------------------------------------------------------------
dict(
    slug_en='2026-12-paper-ratio-rpi-rats', slug_es='2026-12-nota-razon-rpi-ratas',
    match='A re-examination of responding on ratio and regulated-probability interval schedules',
    authors='Pérez, O. D., Aitken, M. R. F., Milton, A. L., & Dickinson, A.', year=2018,
    title='A re-examination of responding on ratio and regulated-probability interval schedules',
    venue='Learning and Motivation, 64, 1-8', doi='10.1016/j.lmot.2018.07.003',
    en=dict(
        title='Testing the explanations for ratio and interval schedules in rats',
        desc='Paper note on Pérez, Aitken, Milton & Dickinson (2018), Learning and Motivation. With reward rates matched, rats on a regulated-probability interval schedule responded like rats on a ratio schedule, and the experienced rate correlation fell towards zero with training.',
        cats=['Actions & Habits'],
        sig='Why do animals respond faster on ratio than on interval schedules? Previous evidence on the role of rewarding long pauses was mixed. We re-examined it in rats with carefully matched reward rates, and measured the correlation between response and reward rates that the animals actually experienced, a quantity at the heart of our later dual-system theory.',
        caption='Schematic of the yoked design.',
        sections=[
            ('The question, in plain words', '''
One explanation for the higher response rates on ratio schedules is that interval schedules preferentially reward responses that come after long pauses (inter-response times). A regulated-probability interval (RPI) schedule neutralizes that factor. Some studies still found a ratio advantage with RPI schedules, others did not. We tested the prediction again with rats.
'''),
            ('@diagram', ''),
            ('What we did and found', '''
Three groups of rats pressed a lever under ratio, interval and RPI schedules across two phases, with reward rates matched within each triad of animals.

- At the end of the first phase, the **ratio and RPI groups responded at similar rates**.
- In the second phase, an **interval group yoked to the ratio group responded less than the RPI group**.
- Reward rates were comparable between master and yoked schedules, and the **experienced correlation between response and reward rates was similar and approached zero** as training progressed.
'''),
            ('Why this is important', '''
These data support a role for the reinforcement of long pauses on standard interval schedules, and show that the experienced rate correlation shrinks with extended training. That second observation is a key ingredient of our [dual-system theory](../2026-12-paper-theory-actions-habits/index.html), in which a falling correlation is one reason why behavior becomes habitual with practice.
'''),
        ]),
    es=dict(
        title='Poniendo a prueba las explicaciones de los programas de razón e intervalo en ratas',
        desc='Nota sobre Pérez, Aitken, Milton y Dickinson (2018), Learning and Motivation. Con tasas de recompensa igualadas, las ratas en un programa de intervalo con probabilidad regulada respondieron como las ratas en un programa de razón, y la correlación de tasas experimentada cayó hacia cero con el entrenamiento.',
        cats=['Acciones y hábitos'],
        sig='¿Por qué los animales responden más rápido en programas de razón que de intervalo? La evidencia previa sobre el papel de premiar las pausas largas era mixta. La reexaminamos en ratas con tasas de recompensa cuidadosamente igualadas, y medimos la correlación entre tasas de respuesta y de recompensa que los animales efectivamente experimentaron, una cantidad central en nuestra posterior teoría de dos sistemas.',
        caption='Esquema del diseño acoplado.',
        sections=[
            ('La pregunta, en simple', '''
Una explicación de las mayores tasas de respuesta en programas de razón es que los programas de intervalo premian preferentemente las respuestas que llegan después de pausas largas (tiempos entre respuestas). Un programa de intervalo con probabilidad regulada (RPI) neutraliza ese factor. Algunos estudios igual encontraron una ventaja de la razón con programas RPI y otros no. Volvimos a poner a prueba la predicción con ratas.
'''),
            ('@diagram', ''),
            ('Qué hicimos y encontramos', '''
Tres grupos de ratas presionaban una palanca bajo programas de razón, intervalo y RPI en dos fases, con tasas de recompensa igualadas dentro de cada tríada de animales.

- Al final de la primera fase, **los grupos de razón y RPI respondían a tasas similares**.
- En la segunda fase, **un grupo de intervalo acoplado al grupo de razón respondió menos que el grupo RPI**.
- Las tasas de recompensa fueron comparables entre programas maestros y acoplados, y **la correlación experimentada entre tasas de respuesta y de recompensa fue similar y se acercó a cero** a medida que avanzaba el entrenamiento.
'''),
            ('Por qué es importante', '''
Estos datos respaldan un papel del reforzamiento de pausas largas en los programas de intervalo estándar, y muestran que la correlación de tasas experimentada se reduce con el entrenamiento extenso. Esa segunda observación es un ingrediente clave de nuestra [teoría de dos sistemas](../2026-12-nota-teoria-acciones-habitos/index.html), en que una correlación decreciente es una de las razones por las que la conducta se vuelve habitual con la práctica.
'''),
        ]),
    diagram=dict(
        en=[dict(k='Phase 1', t='Ratio and RPI respond alike', l='Reward rates are matched within each triad of rats.'),
            dict(k='Phase 2', t='Yoked interval responds less than RPI', l='A standard interval schedule yoked to the ratio group.', tone='warm'),
            dict(k='Across training', t='Experienced correlation falls to zero', l='A key ingredient of the later dual-system theory.', hl=True)],
        es=[dict(k='Fase 1', t='Razón y RPI responden igual', l='Las tasas de recompensa están igualadas en cada tríada de ratas.'),
            dict(k='Fase 2', t='El intervalo acoplado responde menos que RPI', l='Un programa de intervalo estándar acoplado al grupo de razón.', tone='warm'),
            dict(k='A lo largo del entrenamiento', t='La correlación experimentada cae a cero', l='Un ingrediente clave de la posterior teoría de dos sistemas.', hl=True)]),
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
]
