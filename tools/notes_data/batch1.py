# Paper notes, batch 1: goal-directed actions, habits and reward schedules.
# Fields: slug_en/slug_es, match (exact pub-title text in publications.qmd), authors, year,
# title, venue, doi, en/es (title, desc, sig, sections, caption, cats), diagram {en, es}.
# A section whose heading is '@diagram' is replaced by the diagram.

NOTES = [
# ---------------------------------------------------------------------------
dict(
    slug_en='2026-12-paper-contingency-interventions', slug_es='2026-12-nota-intervenciones-contingencia',
    match='Human goal-directed behavior is resistant to interventions on the action-outcome contingency',
    authors='Pérez, O. D., Oh, S., Dickinson, A., Arenas, J., & Merlo, E.', year=2026,
    title='Human goal-directed behavior is resistant to interventions on the action-outcome contingency',
    venue='BMC Psychology, 14, 444', doi='10.1186/s40359-026-04115-2',
    en=dict(
        title='Breaking the link between an action and its outcome does not make it a habit',
        desc='Paper note on Pérez, Oh, Dickinson, Arenas & Merlo (2026), BMC Psychology. Extinction and non-contingent rewards reduced responding, but people kept acting with the goal in mind.',
        cats=['Actions & Habits'],
        sig='If an action stops producing its outcome, people do it less. But do they also stop doing it *for* that outcome? We show that, even after the action-outcome link was weakened, human responding still tracked how much the outcome was currently wanted. Weakening an action is not the same as turning it into a habit.',
        caption='Schematic of the design.',
        sections=[
            ('The question, in plain words', '''
A goal-directed action is one we perform because we expect a particular result, so it adjusts as soon as that result becomes less attractive, without having to try the action again. Classic ways of weakening an action include **extinction** (the action simply stops paying off) and **non-contingent training** (the reward keeps arriving, but whether or not you act). Both reduce how much people respond. We asked whether they also change *why* people respond: do the remaining responses stay goal-directed?
'''),
            ('@diagram', ''),
            ('What we did', '''
Participants learned two different actions, each producing a distinct outcome. One group then went through extinction: one previously rewarded action stopped producing its outcome. The other group received non-contingent training, in which outcomes appeared independently of what participants did. Finally, we made one of the two outcomes less desirable (outcome devaluation) and tested responding with no outcomes delivered.
'''),
            ('What we found', '''
Both interventions clearly reduced responding. Yet in both groups responding remained **sensitive to the current value of the outcome**: people still responded less for the devalued outcome. Weakening the action-outcome relation reduced behavior without making it habitual.
'''),
            ('Why this is important', '''
In everyday terms, cutting the link between an action and its payoff makes people act less, but what is left still follows their goals. This matters for theories of goal-directed control, including our own [rate-correlation theory](../2026-12-paper-theory-actions-habits/index.html), which have to explain how knowledge of what an action causes survives when the action stops paying off. It also cautions against reading any drop in responding as a sign that a habit has formed or been broken.
'''),
        ]),
    es=dict(
        title='Romper el vínculo entre una acción y su resultado no la convierte en hábito',
        desc='Nota sobre Pérez, Oh, Dickinson, Arenas y Merlo (2026), BMC Psychology. La extinción y las recompensas no contingentes redujeron la respuesta, pero las personas siguieron actuando en función de la meta.',
        cats=['Acciones y hábitos'],
        sig='Si una acción deja de producir su resultado, las personas la realizan menos. Pero ¿dejan también de hacerla *por* ese resultado? Mostramos que, aun después de debilitar el vínculo entre acción y resultado, la respuesta humana seguía dependiendo de cuánto se deseaba el resultado en ese momento. Debilitar una acción no es lo mismo que convertirla en hábito.',
        caption='Esquema del diseño.',
        sections=[
            ('La pregunta, en simple', '''
Una acción dirigida a metas es una que realizamos porque esperamos un resultado particular, por lo que se ajusta apenas ese resultado se vuelve menos atractivo, sin necesidad de volver a probar la acción. Dos formas clásicas de debilitar una acción son la **extinción** (la acción simplemente deja de rendir) y el **entrenamiento no contingente** (la recompensa sigue llegando, pero independientemente de lo que uno haga). Ambas reducen cuánto responden las personas. Nos preguntamos si también cambian *por qué* responden: ¿siguen siendo dirigidas a metas las respuestas que quedan?
'''),
            ('@diagram', ''),
            ('Qué hicimos', '''
Los participantes aprendieron dos acciones distintas, cada una con un resultado diferente. Luego, un grupo pasó por extinción: una acción antes recompensada dejó de producir su resultado. El otro grupo recibió entrenamiento no contingente, en que los resultados aparecían independientemente de lo que hicieran. Finalmente, hicimos que uno de los dos resultados fuera menos deseable (devaluación del resultado) y medimos la respuesta sin entregar resultados.
'''),
            ('Qué encontramos', '''
Ambas intervenciones redujeron claramente la respuesta. Sin embargo, en los dos grupos la respuesta siguió siendo **sensible al valor actual del resultado**: las personas respondían menos por el resultado devaluado. Debilitar la relación entre acción y resultado redujo la conducta sin volverla habitual.
'''),
            ('Por qué es importante', '''
En términos cotidianos, cortar el vínculo entre una acción y su recompensa hace que las personas actúen menos, pero lo que queda sigue guiado por sus metas. Esto es relevante para las teorías del control dirigido a metas, incluida nuestra [teoría de correlación de tasas](../2026-12-nota-teoria-acciones-habitos/index.html), que deben explicar cómo el conocimiento de lo que causa una acción sobrevive cuando la acción deja de rendir. También advierte contra interpretar cualquier caída en la respuesta como señal de que se formó o se rompió un hábito.
'''),
        ]),
    diagram=dict(
        en=[dict(k='1 · Learn', t='Two actions, two outcomes', l='Each action produces its own distinct outcome.'),
            dict(k='2 · Weaken the link', t='Extinction or non-contingent outcomes', l='One group: the action stops paying off. Other group: outcomes arrive regardless of responding.', tone='warm'),
            dict(k='3 · Devalue', t='One outcome becomes less desirable', l='The test is run without delivering any outcome.'),
            dict(k='4 · Result', t='Still goal-directed', l='Responding dropped, but people still responded less for the devalued outcome.', hl=True)],
        es=[dict(k='1 · Aprender', t='Dos acciones, dos resultados', l='Cada acción produce su propio resultado.'),
            dict(k='2 · Debilitar el vínculo', t='Extinción o resultados no contingentes', l='Un grupo: la acción deja de rendir. Otro grupo: los resultados llegan sin importar la respuesta.', tone='warm'),
            dict(k='3 · Devaluar', t='Un resultado se vuelve menos deseable', l='La prueba se hace sin entregar ningún resultado.'),
            dict(k='4 · Resultado', t='Sigue dirigida a metas', l='La respuesta bajó, pero las personas respondían menos por el resultado devaluado.', hl=True)]),
),
# ---------------------------------------------------------------------------
dict(
    slug_en='2026-12-paper-delayed-rewards', slug_es='2026-12-nota-recompensas-demoradas',
    match='Delayed rewards weaken human goal directed actions',
    authors='Pérez, O. D., & Urcelay, G. P.', year=2025,
    title='Delayed rewards weaken human goal directed actions',
    venue='npj Science of Learning, 10(1), 36', doi='10.1038/s41539-025-00325-2',
    en=dict(
        title='When feedback comes late, actions lose touch with their goals',
        desc='Paper note on Pérez & Urcelay (2025), npj Science of Learning. Delaying the outcome of an action makes people act less and makes their actions less sensitive to what the outcome is worth.',
        cats=['Actions & Habits'],
        sig='Many of our choices pay off only later: savings, investments, diets, studying. Across three experiments with 290 people, we found that delaying feedback weakened the link between actions and their outcomes, the very link that keeps behavior goal-directed. People acted less, and adjusted less when the value of the outcome changed.',
        caption='Schematic of the design.',
        sections=[
            ('The question, in plain words', '''
A goal-directed action depends on two things: knowing that the action causes an outcome, and caring about that outcome. Work in animals suggested that putting a delay between an action and its outcome weakens the first ingredient. We tested whether the same happens in people.
'''),
            ('@diagram', ''),
            ('What we did', '''
Participants made fictitious investments in two companies. In one context, feedback about each investment came immediately; in another, it came after a delay. After training, they were told that market conditions had changed: one company had improved and the other had worsened. This is an outcome revaluation: a goal-directed investor should shift towards the improved company.
'''),
            ('What we found', '''
- Investment rates were **lower with delayed feedback**, in all three experiments.
- Adjustment to the market news (outcome revaluation) was **stronger with immediate feedback**.
- People also reported **weaker knowledge** of which action led to which outcome when feedback was delayed.
'''),
            ('Why this is important', '''
Delays do not just make rewards less attractive; they make it harder to learn what our actions cause. This fits the [rate-correlation theory](../2026-12-paper-theory-actions-habits/index.html), in which goal-directed control depends on detecting how outcomes covary with our actions. It also suggests why behaviors whose consequences arrive late, such as saving, exercising or taking medication, are hard to keep under flexible, goal-directed control, and why timely feedback can help.
'''),
        ]),
    es=dict(
        title='Cuando la retroalimentación llega tarde, las acciones pierden contacto con sus metas',
        desc='Nota sobre Pérez y Urcelay (2025), npj Science of Learning. Demorar el resultado de una acción hace que las personas actúen menos y que sus acciones sean menos sensibles al valor del resultado.',
        cats=['Acciones y hábitos'],
        sig='Muchas de nuestras decisiones rinden frutos solo después: ahorrar, invertir, hacer dieta, estudiar. En tres experimentos con 290 personas encontramos que demorar la retroalimentación debilitó el vínculo entre las acciones y sus resultados, justamente el vínculo que mantiene la conducta dirigida a metas. Las personas actuaron menos y se ajustaron menos cuando cambió el valor del resultado.',
        caption='Esquema del diseño.',
        sections=[
            ('La pregunta, en simple', '''
Una acción dirigida a metas depende de dos cosas: saber que la acción causa un resultado y que ese resultado nos importe. Trabajos en animales sugerían que poner una demora entre la acción y su resultado debilita el primer ingrediente. Pusimos a prueba si ocurre lo mismo en personas.
'''),
            ('@diagram', ''),
            ('Qué hicimos', '''
Los participantes hacían inversiones ficticias en dos empresas. En un contexto, la retroalimentación de cada inversión llegaba de inmediato; en otro, llegaba con demora. Después del entrenamiento se les informó que las condiciones del mercado habían cambiado: una empresa había mejorado y la otra había empeorado. Esto es una revaloración del resultado: un inversionista dirigido a metas debería moverse hacia la empresa que mejoró.
'''),
            ('Qué encontramos', '''
- Las tasas de inversión fueron **menores con retroalimentación demorada**, en los tres experimentos.
- El ajuste a la noticia del mercado (revaloración del resultado) fue **más fuerte con retroalimentación inmediata**.
- Las personas también reportaron un **conocimiento más débil** de qué acción llevaba a qué resultado cuando la retroalimentación se demoraba.
'''),
            ('Por qué es importante', '''
Las demoras no solo hacen menos atractivas las recompensas; hacen más difícil aprender lo que causan nuestras acciones. Esto calza con la [teoría de correlación de tasas](../2026-12-nota-teoria-acciones-habitos/index.html), en que el control dirigido a metas depende de detectar cómo los resultados covarían con nuestras acciones. También sugiere por qué las conductas cuyas consecuencias llegan tarde, como ahorrar, hacer ejercicio o tomar un medicamento, son difíciles de mantener bajo un control flexible y dirigido a metas, y por qué una retroalimentación oportuna puede ayudar.
'''),
        ]),
    diagram=dict(
        en=[dict(k='1 · Invest', t='Two companies, two contexts', l='Feedback on each investment is immediate in one context and delayed in the other.'),
            dict(k='2 · Market news', t='One company improves, the other worsens', l='An outcome revaluation: a goal-directed investor should switch.'),
            dict(k='3 · Result', t='Delays weaken goal-directed control', l='Less investing, weaker adjustment to the news and weaker action-outcome knowledge after delayed feedback.', hl=True)],
        es=[dict(k='1 · Invertir', t='Dos empresas, dos contextos', l='La retroalimentación es inmediata en un contexto y demorada en el otro.'),
            dict(k='2 · Noticia del mercado', t='Una empresa mejora y la otra empeora', l='Una revaloración del resultado: un inversionista dirigido a metas debería cambiar.'),
            dict(k='3 · Resultado', t='Las demoras debilitan el control dirigido a metas', l='Menos inversión, menor ajuste a la noticia y menor conocimiento acción-resultado con retroalimentación demorada.', hl=True)]),
),
# ---------------------------------------------------------------------------
dict(
    slug_en='2026-12-paper-dual-system-avoidance', slug_es='2026-12-nota-evitacion-dos-sistemas',
    match='Dual-system free-operant avoidance: extension of a theory',
    authors='Pérez, O. D., & Dickinson, A.', year=2024,
    title='Dual-system free-operant avoidance: extension of a theory',
    venue='Journal of Experimental Psychology: Animal Learning and Cognition, 50(3), 225-234', doi='10.1037/xan0000377',
    en=dict(
        title='Avoiding danger with goals and with habits',
        desc='Paper note on Pérez & Dickinson (2024), JEP: Animal Learning and Cognition. We extend our dual-system theory of rewarded behavior to avoidance, where actions prevent something bad.',
        cats=['Actions & Habits', 'Theory'],
        sig='Much of what we do is not about getting rewards but about preventing bad things: locking the door, checking the stove, avoiding a feared situation. We show that the same two systems that control reward seeking, one goal-directed and one habitual, can explain avoidance, including why it can persist long after the danger is gone.',
        caption='The two systems applied to avoidance.',
        sections=[
            ('The question, in plain words', '''
In avoidance, a response is "rewarded" by something that does *not* happen. That makes it a puzzle for learning theories: what exactly reinforces the action? Our [theory of actions and habits](../2026-12-paper-theory-actions-habits/index.html) explained rewarded behavior with two cooperating systems. Here we asked whether the same framework can account for avoidance.
'''),
            ('@diagram', ''),
            ('What the extension proposes', '''
- The **goal-directed system** tracks how the rate of aversive events goes down as responding goes up. This explains why avoidance increases both with the experienced rate of negative reinforcement and with the difference between that rate and the rate programmed by the avoidance schedule.
- The **habit system** is reinforced by the feedback that each response generates. Because those feedback stimuli are never followed by danger, they become **safety signals**, and safety itself reinforces the habit.
'''),
            ('Why this is important', '''
The distinction between goal-directed and habitual control has mostly been studied with rewards. Showing that it applies to aversive control matters for understanding conditions in which avoidance becomes excessive and rigid, such as anxiety disorders and obsessive-compulsive disorder, where people may keep avoiding even when they know the danger is gone. Our later experiments on [punishment](../2026-12-paper-value-control-of-punishment/index.html) follow the same logic.
'''),
        ]),
    es=dict(
        title='Evitar el peligro con metas y con hábitos',
        desc='Nota sobre Pérez y Dickinson (2024), JEP: Animal Learning and Cognition. Extendemos nuestra teoría de dos sistemas de la conducta recompensada a la evitación, en que las acciones previenen algo malo.',
        cats=['Acciones y hábitos', 'Teoría'],
        sig='Mucho de lo que hacemos no busca obtener recompensas sino prevenir cosas malas: cerrar la puerta con llave, revisar la cocina, evitar una situación temida. Mostramos que los mismos dos sistemas que controlan la búsqueda de recompensas, uno dirigido a metas y otro habitual, pueden explicar la evitación, incluido por qué puede persistir mucho después de que el peligro desapareció.',
        caption='Los dos sistemas aplicados a la evitación.',
        sections=[
            ('La pregunta, en simple', '''
En la evitación, una respuesta es "recompensada" por algo que *no* ocurre. Eso la vuelve un enigma para las teorías del aprendizaje: ¿qué es exactamente lo que refuerza la acción? Nuestra [teoría de las acciones y los hábitos](../2026-12-nota-teoria-acciones-habitos/index.html) explicaba la conducta recompensada con dos sistemas que cooperan. Aquí nos preguntamos si el mismo marco puede dar cuenta de la evitación.
'''),
            ('@diagram', ''),
            ('Qué propone la extensión', '''
- El **sistema dirigido a metas** registra cómo baja la tasa de eventos aversivos a medida que sube la respuesta. Esto explica por qué la evitación aumenta tanto con la tasa experimentada de reforzamiento negativo como con la diferencia entre esa tasa y la que programa el esquema de evitación.
- El **sistema de hábitos** se refuerza con la retroalimentación que genera cada respuesta. Como esos estímulos de retroalimentación nunca son seguidos por peligro, se convierten en **señales de seguridad**, y la seguridad misma refuerza el hábito.
'''),
            ('Por qué es importante', '''
La distinción entre control dirigido a metas y habitual se ha estudiado sobre todo con recompensas. Mostrar que se aplica al control aversivo importa para entender condiciones en que la evitación se vuelve excesiva y rígida, como los trastornos de ansiedad y el trastorno obsesivo-compulsivo, en que las personas pueden seguir evitando aun sabiendo que el peligro ya no está. Nuestros experimentos posteriores sobre [castigo](../2026-12-nota-control-por-valor-del-castigo/index.html) siguen la misma lógica.
'''),
        ]),
    diagram=dict(
        en=[dict(k='Goal-directed system', t='"Does responding more mean fewer bad events?"', l='Tracks how the rate of aversive events falls as the response rate rises.'),
            dict(k='Habit system', t='Safety signals reinforce the response', l='Feedback from each response is never followed by danger, so it becomes a safety signal that strengthens the habit.', tone='warm'),
            dict(k='Together', t='Avoidance behavior', l='The two outputs summate, as in rewarded behavior.', hl=True)],
        es=[dict(k='Sistema dirigido a metas', t='"¿Responder más significa menos eventos malos?"', l='Registra cómo baja la tasa de eventos aversivos cuando sube la tasa de respuesta.'),
            dict(k='Sistema de hábitos', t='Las señales de seguridad refuerzan la respuesta', l='La retroalimentación de cada respuesta nunca es seguida por peligro, así que se vuelve una señal de seguridad que fortalece el hábito.', tone='warm'),
            dict(k='En conjunto', t='Conducta de evitación', l='Los dos aportes se suman, igual que en la conducta recompensada.', hl=True)]),
),
# ---------------------------------------------------------------------------
dict(
    slug_en='2026-12-paper-rate-correlation-humans', slug_es='2026-12-nota-correlacion-tasas-humanos',
    match='Instrumental behavior in humans is sensitive to the correlation between response rate and reward rate',
    authors='Pérez, O. D.', year=2021,
    title='Instrumental behavior in humans is sensitive to the correlation between response rate and reward rate',
    venue='Psychonomic Bulletin & Review, 28, 649-656', doi='10.3758/s13423-020-01830-8',
    en=dict(
        title='People work harder when doing more brings more',
        desc='Paper note on Pérez (2021), Psychonomic Bulletin & Review. Even with reward probabilities and reward rates matched, people responded more when their response rate and reward rate were correlated.',
        cats=['Actions & Habits'],
        sig='A key assumption of our theory is that goal-directed behavior is driven by the correlation between how often we act and how often we are rewarded. This study shows that human actions are indeed sensitive to that correlation, even when the chance of reward per response and the overall amount of reward are held equal.',
        caption='Logic of the matching design.',
        sections=[
            ('The question, in plain words', '''
Imagine two jobs that pay the same per task and the same per hour. In one, working faster earns you more; in the other, it does not. Would you work harder in the first? The [rate-correlation theory](../2026-12-paper-theory-actions-habits/index.html) says yes, because goal-directed control tracks whether acting more brings more reward. Testing this requires separating the correlation from other differences between schedules.
'''),
            ('@diagram', ''),
            ('What we did', '''
Using a within-subject design, participants were trained under **ratio** contingencies (where responding more brings more reward) and **interval** contingencies (where it barely does). We matched the conditions either in reward probability per response or in reward rate, so that the only remaining difference was the correlation between response rate and reward rate.
'''),
            ('What we found', '''
- Performance was **higher under ratio contingencies** with both types of matching.
- Two kinds of interval schedules with the same correlational properties but **different reward probabilities produced no difference** in performance.
'''),
            ('Why this is important', '''
These results point to the correlation between acting and being rewarded, rather than the probability of reward for each response, as what drives goal-directed performance in humans. This was a direct test of a central assumption of the dual-system theory, and it suggests that environments where effort visibly pays off sustain more goal-directed engagement.
'''),
        ]),
    es=dict(
        title='Las personas se esfuerzan más cuando hacer más trae más',
        desc='Nota sobre Pérez (2021), Psychonomic Bulletin & Review. Aun igualando la probabilidad y la tasa de recompensa, las personas respondieron más cuando su tasa de respuesta y su tasa de recompensa estaban correlacionadas.',
        cats=['Acciones y hábitos'],
        sig='Un supuesto clave de nuestra teoría es que la conducta dirigida a metas depende de la correlación entre cuán seguido actuamos y cuán seguido somos recompensados. Este estudio muestra que las acciones humanas son efectivamente sensibles a esa correlación, incluso cuando la probabilidad de recompensa por respuesta y la cantidad total de recompensa se mantienen iguales.',
        caption='Lógica del diseño de igualación.',
        sections=[
            ('La pregunta, en simple', '''
Imagina dos trabajos que pagan lo mismo por tarea y lo mismo por hora. En uno, trabajar más rápido te hace ganar más; en el otro, no. ¿Trabajarías más en el primero? La [teoría de correlación de tasas](../2026-12-nota-teoria-acciones-habitos/index.html) dice que sí, porque el control dirigido a metas registra si actuar más trae más recompensa. Ponerlo a prueba exige separar la correlación de otras diferencias entre programas.
'''),
            ('@diagram', ''),
            ('Qué hicimos', '''
Con un diseño intrasujeto, los participantes fueron entrenados bajo contingencias de **razón** (en que responder más trae más recompensa) y de **intervalo** (en que casi no lo hace). Igualamos las condiciones ya sea en la probabilidad de recompensa por respuesta o en la tasa de recompensa, de modo que la única diferencia restante fuera la correlación entre tasa de respuesta y tasa de recompensa.
'''),
            ('Qué encontramos', '''
- El desempeño fue **mayor bajo contingencias de razón** con ambos tipos de igualación.
- Dos tipos de programas de intervalo con las mismas propiedades correlacionales pero **distinta probabilidad de recompensa no produjeron diferencias** en el desempeño.
'''),
            ('Por qué es importante', '''
Estos resultados apuntan a que lo que impulsa el desempeño dirigido a metas en humanos es la correlación entre actuar y ser recompensado, y no la probabilidad de recompensa de cada respuesta. Fue una prueba directa de un supuesto central de la teoría de dos sistemas, y sugiere que los entornos en que el esfuerzo rinde visiblemente sostienen un compromiso más dirigido a metas.
'''),
        ]),
    diagram=dict(
        en=[dict(k='Ratio contingency', t='Acting more brings more reward', l='Strong correlation between response rate and reward rate.'),
            dict(k='Interval contingency', t='Acting more barely changes reward', l='Weak correlation, with reward probability or reward rate matched to the ratio condition.', tone='warm'),
            dict(k='Result', t='More responding under ratio', l='With both kinds of matching. Interval schedules with equal correlation but different probabilities did not differ.', hl=True)],
        es=[dict(k='Contingencia de razón', t='Actuar más trae más recompensa', l='Correlación fuerte entre tasa de respuesta y tasa de recompensa.'),
            dict(k='Contingencia de intervalo', t='Actuar más casi no cambia la recompensa', l='Correlación débil, con probabilidad o tasa de recompensa igualada a la condición de razón.', tone='warm'),
            dict(k='Resultado', t='Más respuesta bajo razón', l='Con ambos tipos de igualación. Programas de intervalo con igual correlación pero distinta probabilidad no difirieron.', hl=True)]),
),
# ---------------------------------------------------------------------------
dict(
    slug_en='2026-12-paper-causal-beliefs-actions', slug_es='2026-12-nota-creencias-causales-acciones',
    match='Evidence for a dissociation between causal beliefs and instrumental actions',
    authors='Pérez, O. D., & Soto, F. A.', year=2020,
    title='Evidence for a dissociation between causal beliefs and instrumental actions',
    venue='Quarterly Journal of Experimental Psychology, 73(4), 495-503', doi='10.1177/1747021819899808',
    en=dict(
        title='What we believe about our actions and what we do can come apart',
        desc='Paper note on Pérez & Soto (2020), Quarterly Journal of Experimental Psychology. People responded more on ratio than interval schedules, yet judged both as equally effective.',
        cats=['Actions & Habits', 'Causal learning'],
        sig='It is natural to assume that we act more when we believe our actions are more effective. We found that, under free-operant training, people responded more on one type of schedule than another while rating the causal effectiveness of their actions as the same. Performance and causal beliefs need not come from the same psychological process.',
        caption='Schematic of the main result.',
        sections=[
            ('The question, in plain words', '''
Earlier human studies found that how much people perform an action and how effective they believe it is tend to go together, both following the probability that the action leads to a reward. Animal studies, however, show that performance differs between ratio and interval schedules even when reward probability is matched. We asked whether beliefs would follow performance in that situation.
'''),
            ('@diagram', ''),
            ('What we did and found', '''
In two experiments, participants responded freely under ratio and interval schedules with matched reward probabilities, and also rated how effective their action was in producing the reward.

- Performance was **higher under ratio than interval** training.
- Causal beliefs were **similar in both conditions**, despite the difference in performance.
- When reward probabilities were raised in Experiment 2, **beliefs went up but performance went down**.
'''),
            ('Why this is important', '''
If beliefs and actions can move in opposite directions, asking people what they think their actions achieve is not a reliable window into what controls their behavior. This dissociation is consistent with the idea that free-operant performance is driven by the correlation between response and reward rates, which people may not explicitly represent, and it matters for any intervention that relies on changing beliefs in order to change behavior.
'''),
        ]),
    es=dict(
        title='Lo que creemos sobre nuestras acciones y lo que hacemos puede separarse',
        desc='Nota sobre Pérez y Soto (2020), Quarterly Journal of Experimental Psychology. Las personas respondían más en programas de razón que de intervalo, pero juzgaban ambos como igualmente efectivos.',
        cats=['Acciones y hábitos', 'Aprendizaje causal'],
        sig='Es natural suponer que actuamos más cuando creemos que nuestras acciones son más efectivas. Encontramos que, en entrenamiento operante libre, las personas respondían más en un tipo de programa que en otro mientras evaluaban igual la efectividad causal de sus acciones. El desempeño y las creencias causales no necesariamente provienen del mismo proceso psicológico.',
        caption='Esquema del resultado principal.',
        sections=[
            ('La pregunta, en simple', '''
Estudios previos en humanos encontraron que cuánto realizan las personas una acción y cuán efectiva creen que es tienden a ir juntos, ambos siguiendo la probabilidad de que la acción lleve a una recompensa. Sin embargo, los estudios en animales muestran que el desempeño difiere entre programas de razón y de intervalo aun cuando la probabilidad de recompensa está igualada. Nos preguntamos si las creencias seguirían al desempeño en esa situación.
'''),
            ('@diagram', ''),
            ('Qué hicimos y encontramos', '''
En dos experimentos, los participantes respondían libremente bajo programas de razón y de intervalo con probabilidades de recompensa igualadas, y además evaluaban cuán efectiva era su acción para producir la recompensa.

- El desempeño fue **mayor con entrenamiento de razón que de intervalo**.
- Las creencias causales fueron **similares en ambas condiciones**, pese a la diferencia en desempeño.
- Cuando se aumentaron las probabilidades de recompensa en el Experimento 2, **las creencias subieron pero el desempeño bajó**.
'''),
            ('Por qué es importante', '''
Si las creencias y las acciones pueden moverse en direcciones opuestas, preguntarle a las personas qué creen que logran sus acciones no es una ventana confiable a lo que controla su conducta. Esta disociación es consistente con la idea de que el desempeño operante libre depende de la correlación entre tasas de respuesta y de recompensa, que las personas pueden no representar explícitamente, y es relevante para cualquier intervención que busque cambiar la conducta cambiando creencias.
'''),
        ]),
    diagram=dict(
        en=[dict(k='Training', t='Ratio vs. interval schedules', l='Reward probability per response is matched between the two.'),
            dict(k='Behavior', t='More responding on ratio', l='Performance clearly differs between schedules.', tone='warm'),
            dict(k='Beliefs', t='Same judged effectiveness', l='Causal ratings do not follow the difference in performance.', hl=True)],
        es=[dict(k='Entrenamiento', t='Programas de razón vs. intervalo', l='La probabilidad de recompensa por respuesta está igualada.'),
            dict(k='Conducta', t='Más respuesta en razón', l='El desempeño difiere claramente entre programas.', tone='warm'),
            dict(k='Creencias', t='Misma efectividad percibida', l='Los juicios causales no siguen la diferencia de desempeño.', hl=True)]),
),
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
    slug_en='2026-12-paper-multilab-training-duration', slug_es='2026-12-nota-multilaboratorio-entrenamiento',
    match='Determining the effects of training duration on the behavioral expression of habitual control in humans: a multi-laboratory investigation',
    authors='Pool, E. R.*, Gera, R.*, Fransen, A.*, Pérez, O. D.*, Cremer, A.*, Aleksic, M.*, Tanwisuth, S.*, Quail, S.*, Ceceli, A., Manfredi, D., Nave, G., Tricomi, E., Balleine, B., Schonberg, T., Schwabe, L., & O\'Doherty, J. P.', year=2022,
    title='Determining the effects of training duration on the behavioral expression of habitual control in humans: a multi-laboratory investigation',
    venue='Learning & Memory', doi='10.31234/osf.io/z756h',
    en=dict(
        title='Does more practice create habits in humans? A four-lab test',
        desc='Paper note on Pool, Gera, Fransen, Pérez et al. (2022), Learning & Memory. A preregistered consortium study found no overall effect of training length on habits, but stress appeared to moderate it.',
        cats=['Actions & Habits'],
        sig='In rats, more training reliably turns actions into habits. In humans the evidence was contradictory. Four laboratories joined forces in a preregistered study to settle the question. Training length alone did not produce habits, but people under high affective stress seemed to be habitual from the start, pointing to individual differences as a key piece of the puzzle.',
        caption='Schematic of the consortium design.',
        sections=[
            ('The question, in plain words', '''
A classic finding in animals is that an action is goal-directed after moderate training but becomes a habit after extensive training. Human studies trying to reproduce this have reported contradictory results. To get a definitive answer, we formed a consortium in which four laboratories ran the same preregistered experiment manipulating the amount of training.
'''),
            ('@diagram', ''),
            ('What we found', '''
- There was **no statistical evidence for a main effect of training amount** on the formation and expression of habits.
- Exploratory analyses suggested a **moderating role of affective stress**: people lower in affective stress were initially goal-directed and became habitual with more training, whereas people high in affective stress were already habitual after moderate training.
'''),
            ('Why this is important', '''
Large, preregistered, multi-site studies are the most reliable way to settle a contested question. This one suggests that simply repeating an action is not enough to create habits in humans in the lab, and that individual differences such as stress and anxiety need to be taken into account. Our later [study of the posterior putamen](../2026-12-paper-putamen-habits/index.html) took a related approach, using natural differences between people instead of trying to force habits through overtraining.
'''),
        ]),
    es=dict(
        title='¿Crea hábitos la práctica en humanos? Una prueba en cuatro laboratorios',
        desc='Nota sobre Pool, Gera, Fransen, Pérez et al. (2022), Learning & Memory. Un estudio preregistrado en consorcio no encontró un efecto general de la duración del entrenamiento sobre los hábitos, pero el estrés pareció moderarlo.',
        cats=['Acciones y hábitos'],
        sig='En ratas, más entrenamiento convierte de forma confiable las acciones en hábitos. En humanos la evidencia era contradictoria. Cuatro laboratorios unieron fuerzas en un estudio preregistrado para resolver la pregunta. La duración del entrenamiento por sí sola no produjo hábitos, pero las personas con alto estrés afectivo parecían ser habituales desde el comienzo, lo que apunta a las diferencias individuales como una pieza clave del problema.',
        caption='Esquema del diseño del consorcio.',
        sections=[
            ('La pregunta, en simple', '''
Un hallazgo clásico en animales es que una acción es dirigida a metas después de un entrenamiento moderado pero se vuelve hábito después de un entrenamiento extenso. Los estudios en humanos que intentaron reproducirlo han reportado resultados contradictorios. Para obtener una respuesta definitiva formamos un consorcio en que cuatro laboratorios realizaron el mismo experimento preregistrado manipulando la cantidad de entrenamiento.
'''),
            ('@diagram', ''),
            ('Qué encontramos', '''
- **No hubo evidencia estadística de un efecto principal de la cantidad de entrenamiento** sobre la formación y expresión de hábitos.
- Análisis exploratorios sugirieron un **papel moderador del estrés afectivo**: las personas con menor estrés afectivo eran inicialmente dirigidas a metas y se volvían habituales con más entrenamiento, mientras que las personas con alto estrés afectivo ya eran habituales después de un entrenamiento moderado.
'''),
            ('Por qué es importante', '''
Los estudios grandes, preregistrados y multicéntricos son la forma más confiable de resolver una pregunta en disputa. Este sugiere que repetir una acción no basta para crear hábitos en humanos en el laboratorio, y que hay que considerar diferencias individuales como el estrés y la ansiedad. Nuestro posterior [estudio del putamen posterior](../2026-12-nota-putamen-habitos/index.html) siguió un enfoque relacionado, usando las diferencias naturales entre personas en vez de intentar forzar hábitos mediante sobreentrenamiento.
'''),
        ]),
    diagram=dict(
        en=[dict(k='Design', t='Four labs, one preregistered protocol', l='Moderate versus extensive training, followed by outcome devaluation.'),
            dict(k='Main result', t='No overall effect of training length', l='More practice alone did not produce habits.', tone='warm'),
            dict(k='Exploratory', t='Stress moderates habit expression', l='High affective stress: habitual already after moderate training.', hl=True)],
        es=[dict(k='Diseño', t='Cuatro laboratorios, un protocolo preregistrado', l='Entrenamiento moderado versus extenso, seguido de devaluación del resultado.'),
            dict(k='Resultado principal', t='Sin efecto general de la duración del entrenamiento', l='La práctica por sí sola no produjo hábitos.', tone='warm'),
            dict(k='Exploratorio', t='El estrés modera la expresión de hábitos', l='Alto estrés afectivo: habitual ya con entrenamiento moderado.', hl=True)]),
),
]
