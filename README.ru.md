# BGS: арифметический квантовый хаос и спектральная универсальность

*Исследовательская программа Максима Чурилова для одного фиксированного квантового отображения.*

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.23919483.svg)](https://doi.org/10.5281/zenodo.23919483)
[![Проверки](https://github.com/ChurilovMaksim/BGS/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/ChurilovMaksim/BGS/actions/workflows/ci.yml)
[![Рукопись](https://img.shields.io/badge/research-manuscript-blue)](manuscript/README.md)

[English](README.md) · [Научная рукопись](manuscript/README.md) · [Самостоятельная монография](manuscript/monograph/BGS_standalone_edition.pdf) · [Результаты](RESULTS.md) · [Реестр утверждений](record/claim_registry.md) · [Открытые задачи](mathematics/open_questions.md) · [Атлас корпуса](docs/corpus_atlas.md) · [Независимый аудит](record/audits/legacy_historical_audit_20261228.md)

## О чём гипотеза

Гипотеза Бохигаса — Джаннони — Шмита связывает локальную статистику квантовых спектров хаотических систем с универсальными законами теории случайных матриц. В этой работе изучается одно явно заданное нелинейное возмущение квантования гиперболического автоморфизма тора, где арифметические возвраты и квантовая интерференция рассматриваются в рамках одной модели.

Цель — строгий ответ именно для **неизменённого детерминированного отображения**, в том числе на масштабе времени Гейзенберга, а не для ансамбля случайных фаз. Гипотеза BGS при фиксированной связи и полное знаковое сравнение следов остаются открытыми. Репозиторий содержит доказательства вспомогательных результатов, точные конечные сертификаты, условные утверждения и контрпримеры к недостаточным стратегиям доказательства.

## Недавняя полная теорема: одновременный квантовый шум и классические резонансы

Для достаточно слабых фиксированных аналитических гамильтоновых возмущений гиперболических симплектических автоморфизмов тора полный шумовой квантовый спектр сходится к классическим корреляционным резонансам при $\epsilon_N\to0$ и $N\epsilon_N/\sqrt{\log N}\to\infty$. В частности, это включает логарифмический масштаб обратной размерности, обсуждавшийся [Нонненмахером в 2003 году](https://arxiv.org/abs/nlin/0301014). Масштаб резок как универсальная гарантия для указанного класса, включая арифметические последовательности линейных карт.

- [Полный спектральный предел и резкий масштаб](mathematics/fixed-map/general_analytic_hyperbolic_torus_simultaneous_gaussian_noise_and_sharp_threshold.md)
- [Количественный шумовой детерминант и релаксация](mathematics/fixed-map/general_full_noisy_fredholm_determinant_quantitative_trace_and_poisson_relaxation.md)
- [Секторы настоящих нешумовых переходов и оставшаяся интерференция](mathematics/fixed-map/native_full_chart_net_deck_and_sparse_nonlinear_jump_signed_deletion.md)

Исходная карта с фиксированной связью явно включена **при добавлении шума**. Её неизменённый нешумовой канонический предел остаётся самостоятельной открытой задачей. Исторический приоритет и универсальность для произвольных больших возмущений не утверждаются.

## Точная модель и цель

Используется гиперболическая матрица отображения кота и заданный гамильтониан в квантовании Вейля по средней точке:

$$
S=\begin{pmatrix}3&4\\2&3\end{pmatrix},\qquad
U_N=e^{iN\tau A_N}M_N,\qquad \tau=10^{-80}.
$$

Основная башня текущего парного теста — $N=41^n$, с буквальной фиксированной связью и нулевой граничной характеристикой. Все соглашения закреплены в [каноническом определении модели](mathematics/fixed-map/fixed_map_resolvent_frontier.md). Эталон — круговой унитарный ансамбль (CUE), для которого средний квадрат модуля следа степени равен $\min(m,N)$ при целых $m\ge1$, а микроскопический предельный процесс — Sine₂.

Ближайшая количественная цель — полный канонический форм-фактор

$$
w(t)=16(1-4|t-3/2|)_+^2,\qquad
V_N=\frac{1}{N^2}\sum_{m\ge1}w(m/N)|\mathrm{Tr}\,U_N^m|^2
\longrightarrow\frac{8}{3}.
$$

Выделенный линейный вклад имеет предел $4$; остальная знаковая сумма должна была бы стремиться к $-4/3$. Ни предел полного $V_N$, ни более сильное факториальное сравнение следов всех порядков пока не доказаны. Слабая сходимость локального точечного процесса к Sine₂ — отдельное утверждение; переход от неё к неограниченным парным статистикам требует дополнительного контроля хвостов локальных чисел точек (например, равномерной интегрируемости их квадратов).

![Рампа, плато CUE и необходимая знаковая поправка](assets/figures/trace_ramp_plateau.svg)

*Аналитический эталон, а не измерения исходного отображения. См. [канонический парный тест](mathematics/open_questions.md#canonical-two-point-test) и [мост от следов к локальной статистике](mathematics/trace-bridge/trace_to_local_statistics_bridge.md).*

## В чём состоит ключевая математическая трудность

Прямой орбитальный вклад уже вычислен. Требуется контролировать интерференцию остальных длинных возвратов, не заменяя их фазы независимыми случайными величинами. Три взаимодополняющих результата описывают конкретные подходы:

- **Точные сокращения.** [Знаковое решето совпадений](mathematics/fixed-map/native_all_start_position_mobius_sieve.md) переорганизует перекрывающиеся условия возврата; [сокращение примитивных вставок](mathematics/fixed-map/native_growing_short_primitive_insertion_library_shore.md) устраняет растущее семейство коротких отклонений вместе с его взаимодействиями во всём каноническом окне. [Перенос парных статистик](mathematics/fixed-map/native_full_radial_primitive_shore_pair_stability.md) расширяет это сокращение на сглаженные и резкие парные произведения с аддитивной ошибкой, стремящейся к нулю.
- **Спектральные ограничения.** [Тождество Абеля — Бляшке](mathematics/fixed-map/native_abel_blaschke_deficit_and_clock_rigidity.md) измеряет отклонение от эквидистантного спектрального минимума, а [относительная устойчивость секулярного определителя](mathematics/fixed-map/native_secular_relative_stability_and_mesoscopic_half_zero_free.md) контролирует скорректированный определитель на конкретном радиальном масштабе. Сами по себе они ещё не дают оценки следов на времени Гейзенберга.
- **Гиперболический уход.** [Точная оценка плотных ветвей наматывания](mathematics/fixed-map/dense_opposite_winding_microscopic_visit_elimination.md) устраняет по знаку большой класс многократных микроскопических возвратов перецентрированных индексов Вейля. [Оценки коротких участков без ненулевых цифр](mathematics/fixed-map/dense_opposite_winding_centered_blank_envelope.md) ограничивают оставшиеся траектории, а [когерентные хорды исходной карты](mathematics/fixed-map/actual_mesoscopic_low_gate_coherent_chord_obstruction.md) показывают, почему отдельные мезоскопические переходы нельзя считать сжимающими. Оставшаяся знаковая интерференция составляет непосредственное препятствие к вычислению полного детерминированного форм-фактора.

Эти результаты ограничивают исходное отображение, но не устанавливают общий закон универсальности. Они доказаны в разных объёмах и не могут складываться как независимые границы полной статистики.

## Точный квантовый перенос и оставшаяся задача нулевого твиста

Последние результаты устанавливают целостный спектральный механизм для **ансамбля всех инвариантных блошевских твистов исходной карты**, не подменяя им фиксированный нулевой твист.

| Установленный результат | Границы |
|---|---|
| [Нулевое квантовое давление и взвешенный перенос](mathematics/fixed-map/native_exact_quantum_modulus_pressure_zero_bloch_transfer.md) | Точное равенство давления и равномерная по периодам нормировка среднего квадрата следа по всем твистам $1+O(e^{-cm})$; общий разрыв спектрального радиуса, не равномерная норма резольвенты. |
| [Полный скорректированный гомоклинический закон Хаара](mathematics/fixed-map/native_full_quantum_corrected_joint_homoclinic_exact_haar_phase.md) и [точная спектральная кратность](mathematics/fixed-map/native_dual_bloch_holonomy_cross_spectral_multiplicity.md) | Учтены линейная, нелинейная и субглавная фазы; полный совместный спектральный тип Хаара кратности $N^2$. Контролируется экспоненциальное семейство физических смещений, но не вся тонкая решётка. |
| [Равномерная локальная ковариация Вейля](mathematics/fixed-map/native_near_balanced_local_weyl_covariance_and_polynomial_holonomy_frame.md) и [гомоклиническое спектральное преобразование](mathematics/fixed-map/native_uniform_dual_holonomy_wiener_and_exact_section_intertwining.md) | На временах $m\asymp N$ положительное локальное среднее изотропно; построено явное хорошо обусловленное полиномиальное семейство голономий при нулевом твисте. Это не оценка отдельного следа. |
| [Голономия $SU(N)$ и все фиксированно-размерные моменты](mathematics/fixed-map/native_full_SU_dual_holonomy_all_fixed_dimension_moments.md) | Для каждого достаточно большого фиксированного $N=41^n$ группа фактических голономий содержит $SU(N)$; моменты по всем твистам стремятся к моментам Хаара, в частности $k!$ при $k\leq N$. Это предел $m\to\infty$ при фиксированном $N$, не равномерная оценка на гейзенберговских часах. |

Различие принципиально: статистика ансамбля твистов исходной карты ещё не отвечает на BGS для выделенного детерминированного нулевого твиста. Равномерная оценка высших тензорных моментов могла бы приблизить решение, но дополнительные относительные метки Вейля не контролируются скалярной нуледековой контракцией. См. [актуальную открытую задачу](mathematics/open_questions.md#december-24-current-fixed-twist-frontier).

## Исходный высший тензорный перенос: давление, критические спаривания и полный оператор Грина

- [Отрицательное диагональное давление и знаковое исключение](mathematics/fixed-map/native_full_diagonal_monitored_pressure_contraction.md): положительный гладкий монитор вблизи полной диагонали сжимается за логарифмическое время; на $m\asymp N$ весь когерентный вклад историй с высокой долей таких наблюдений имеет норму $O(e^{-cm})$.
- **[Полное критическое и логарифмически сверхкритическое объединение спариваний](mathematics/fixed-map/native_full_critical_coherent_pairing_union_trace_two.md):** при $r\le c_a\sqrt{N\log N}$ для достаточно малого фиксированного $c_a$ ровно два собственных значения с алгебраической кратностью лежат в $|z|\ge1-N^{-a}$. Полный след наблюдаемого объединения равен $2+O(N^4e^{-cN^{1-a}})$ со всеми когерентными переключениями внутри него. [Докритическая сходимость в норме](mathematics/fixed-map/native_critical_pairing_hard_chord_monitors_exact_trace.md) остаётся отдельной оценкой. Экспоненциальная обусловленность Грама ограничивает этот метод при полиномиально больших радиусах, но не опровергает предел 2.
- [Равномерный мезоскопический кольцевой выход](mathematics/fixed-map/native_full_microscopic_annulus_all_center_contraction.md) и [полиномиальный принцип локальной плотности](mathematics/fixed-map/native_polynomial_total_band_macro_escape_local_sublevel.md): постоянный разрыв на целом относительном кольце для всех разностей центров и полиномиально растущей микроскопической полосы; истории высокой плотности исключаются экспоненциально. Произвольные переходы между кольцами не покрыты. [Полиномиально широкая радиальная область](mathematics/fixed-map/native_polynomial_radial_slab_collective_free_escape.md) и [знаковый радиальный поток](mathematics/fixed-map/native_microscopic_radial_mourre_flux.md) контролируют более общие переходы между масштабами с явными пограничными условиями.
- [Коллективные свободные нестационарные ворота](mathematics/fixed-map/native_nonstationary_free_collective_trapped_gate.md) и [глобальный спектральный счёт оператора Грина](mathematics/fixed-map/native_complete_green_nearunit_count_trapped_tube_egorov.md): положительная мера Гиббса центров выхода, когерентное выбранное подпространство ранга почти $N^3$, безусловная оценка числа почти единичных собственных значений полной жёсткой компрессии. Её знаковый след на гейзенберговских временах $O(N^{3.001})$, пока не порядка единицы.

- **[Полная микроскопическая компрессия, сходимость в норме](mathematics/fixed-map/native_complete_micro_total_soft_pairing_residence.md):** для достаточно малого фиксированного $a>0$ произвольная последовательность точных суммарных проекторов, содержащих нулевую метку и поддержанных в полосе $R\le N^a$, сжимает дополнение двух перестановочных инвариантов как $O(e^{-cm/\log^6N})$. След равен $2+o(1)$ без наблюдений относительных радиусов и спариваний. [Классический разрыв разностного оператора и полный нулевой квантовый канал](mathematics/fixed-map/native_classical_difference_markov_strict_gap.md) дают собственные классические разрывы и независимое альтернативное доказательство квантовой нулевой полосы (ранее полученный равномерный одношаговый разрыв сильнее).
- [Положительное мягкое объединение спариваний](mathematics/fixed-map/native_polynomial_positive_pairing_union_trace_two.md): для другого точного положительного монитора без обращения почти вырожденного Грама след равен двум вплоть до радиуса $C_0 N^{0.53}$. Это не утверждение о жёстком ортогональном объединении.

- [Равномерное сжатие любой фиксированной ненулевой полосы](mathematics/fixed-map/native_fixed_total_uniform_gap_direct_localization.md): экспоненциальная оценка дополнения с постоянными, независимыми от размерности, в том числе при произвольно меняющихся масках, содержащих нуль. [Точное возобновление полного четвёртого момента](mathematics/fixed-map/native_full_trace_micro_excursion_memory_truncation.md) исключает из всей знаковой ненаблюдаемой суммы чрезмерно длинные завершённые микроскопические посещения посредством аналитической детерминантной оценки.
- [Консервативное рассеяние и квадратичная дальняя память](mathematics/fixed-map/native_micro_elimination_exact_wide_scattering_dwell_budget.md): двухтранзитивная монодромия Флоке даёт видимость всех различных четвёрочных фаз; полиномиальное усечение дальнего оператора гейзенберговской степени невозможно в равномерной норме на окружности. [Явные разделённые широкие квазимоды исходного отображения и несущественный для самого исходного предела контрпример](mathematics/fixed-map/native_broad_green_nonpair_period4_micro_avoiding_pseudospectrum.md) показывают ограниченность одной микроскопической сходимости.
- [Выход из произвольных сдвинутых макрополос за фиксированное число свободных шагов](mathematics/fixed-map/native_translated_outer_total_band_uniform_escape.md): разреженные переходы полиномиально малы, а вся нормированная околопериферическая масса широкого спектра исчезает на любом фиксированном конечном списке узких полос. Не доказана компенсация полного когерентного остатка.

Прямой открытый узел — полная знаковая дальняя фазовая сумма: микроскопическое возобновление контролируется, но истинные фазы и вычеты дальнего оператора на гейзенберговском радиальном масштабе остаются открытыми. Ни одна из этих теорем с наблюдениями сама по себе не устанавливает исходный предел при нулевом твисте.

## Общие математические механизмы

- **[Точный конечномерный согласованный форм-фактор примитивных орбит](mathematics/fixed-map/native_w6_projected_matched_full_canonical_plateau.md).** Физическое примитивное произведение Фредгольма и точное треугольное отражение дают согласованный вклад min(m,N)+O(1) равномерно до m≤BN и каноническое значение 8/3+O(1/N). Несогласованные знаковые произведения остаются открытыми; это не полный предел. [Удаление малой размерности](mathematics/fixed-map/native_full_canonical_rank_aperture_pure_high_reduction.md) сохраняет весь канонический статистический функционал с ошибкой o(1) и устраняет проблему низких мод для одношаговой маркировки инноваций.
- **[Полный локальный пуассоновский спектр в одном фиксированном четырёхмерном семействе Аносова](mathematics/fixed-map/fixed_t4_multiquadratic_allorder_poisson.md).** Мультиквадратичные нормы и точное последовательное устранение p-адических совпадений дают все факториальные корреляции и весь локальный точечный процесс почти для каждого фиксированного аналитического потенциала вдоль N=11²ⁿ. Это усиливает парный закон и теорему о заранее фиксированном порядке; сама котангенциальная модель известна по работе Келмера. [Расширение на примитивные инертные башни](mathematics/fixed-map/inert_primitive_tower_joint_parity_poisson_prevalence.md) даёт независимые пуассоновские пределы обоих чётностных секторов и превалентность в пространстве гладких потенциалов этого специального класса. Это не CUE и не исходное отображение. [На всех нечётных неразветвлённых башнях](mathematics/fixed-map/all_nonramified_towers_weak_poisson_prevalence.md) слабый процесс пуассоновский для общего превалентного потенциала. При этом [на расщеплённых башнях все факториальные моменты у нулевого зазора расходятся](mathematics/fixed-map/split_prime_universal_factorial_divergence.md) для каждого фиксированного гладкого потенциала с точным логарифмическим показателем r−1 по q. [Общая инертная теорема](mathematics/fixed-map/all_inert_orders_full_poisson_prevalence.md) снимает ограничения на порядок и глубину подъёма одновременно для всех целочисленных гиперболических баз и нечётных инертных простых.
- **[Асимптотическое перемешивание исходного отображения в точном расщеплённом базисе](mathematics/fixed-map/native_split_asymptotic_rank_one_cohomological_gram.md).** Матрица квадратов модулей сходится по операторной норме к равномерному переходу ранга один благодаря когомологической жёсткости фаз и компенсации на разреженной решётке. Её [плотный вращательный вклад](mathematics/fixed-map/native_split_singular_gap_and_dense_rotational_ramp.md) в каноническую статистику равен 4. [Единая теорема для всех фиксированных арифметических лагов](mathematics/fixed-map/native_all_fixed_lag_joint_arithmetic_subset_marginal_growth.md) исключает совместные повторения низких и высоких инноваций, включая заданные движущиеся шаблоны и все смешанные пересечения. [Относительная L²-равномерность смещений](mathematics/fixed-map/native_growing_clock_displacement_l2_flatness.md) доказана в явном медленно растущем временном диапазоне. [Перемешивание полного собственного базиса](mathematics/fixed-map/native_affine_spectral_projector_and_eigenbasis_mixing.md) контролирует нормированные цветовые массы при всех временах. Дальний диффузный знаковый остаток открыт. [Совместная теорема о повторяющихся смещениях и изменениях](mathematics/fixed-map/native_joint_vertex_innovation_recurrence_union.md) исключает их полный знаковый вклад при одном выравнивании со всеми пересечениями; остаток диффузен по обоим признакам. [Для всех фиксированных квантовых степеней](mathematics/fixed-map/native_all_fixed_powers_split_mixing_and_renewal.md) теперь доказано то же перемешивание и знаковая компенсация до исчезающей плотности совпадений при одном выравнивании; остаток с очень малым числом контактов открыт.
- **[Полные факториальные пуассоновские законы до произвольного заранее фиксированного порядка](mathematics/fixed-map/highdim_fixed_nonlinear_prescribed_factorial_poisson.md).** Для любого конечного порядка r в явном классе фиксированных аналитических нелинейных отображений Аносова все микроскопические факториальные корреляции до r стремятся к произведению меры Лебега для почти каждого фиксированного потенциала вдоль всей башни. Достаточно большая фиксированная размерность зависит от r. Учтены все кластеры через арифметическое восстановление совпадений и взвешенную оценку частот.
- **[Полный пуассоновский парный закон для явного фиксированного нелинейного семейства](mathematics/fixed-map/fixed_even_skew_full_poisson_pair_limit.md).** Для почти каждого фиксированного набора коэффициентов конкретного чётного аналитического потенциала четырёхмерного симплектического отображения Аносова весь усреднённый форм-фактор сходится к плоскому закону, а микроскопическая факториальная парная мера — к мере Лебега, в том числе отдельно в обоих секторах симметрии обращения. Канонический предел равен 8/3, но ниже гейзенберговского времени закон отличен от CUE. Это другой класс с инвариантным расслоением, не исходное возмущение. Более сильный результат о полном точечном процессе приведён выше.
- [Плотная свободная группа исходных импульсов и статистика порядка](mathematics/fixed-map/native_dense_free_consecutive_kicks_order_sensitivity.md): два последовательных буквальных импульса порождают плотную свободную подгруппу SU(N) на всей башне 41ⁿ. При специально выбранных длинах равномерно перемешанный порядок фиксированных кратностей даёт каноническое значение CUE по вероятности, а блочный порядок с теми же кратностями даёт статистику порядка N. Скорость на гейзенберговском масштабе и предел предписанного порядка не доказаны.
- [Нелинейные арифметические кограницы](mathematics/fixed-map/fixed_nonlinear_odd_skew_exact_isospectral.md): точная квантовая изоспектральность класса фиксированных симплектических перемешивающих отображений Аносова с инвариантным расслоением, в том числе открытого плотного подкласса нечётных потенциалов без C¹-сопряжения с аффинным автоморфизмом. Полный форм-фактор растёт как (400/171)√N вдоль N=7²ⁿ. Это отдельный класс, не исходное возмущение и не общая универсальность.
- [Арифметический парный закон и обратное восстановление](mathematics/fixed-map/general_prime_tower_full_pair_comb.md): полная спектральная формула для точных симплектических квантований вдоль простых степеней, включая многомерное вырождение и отдельный класс нелинейных сопряжённых отображений. Само нарушение арифметической универсальности известно; формула через инварианты Смита отделяет этот класс от исходного нелинейного возмущения.
- [Полный критический знаковый профиль](mathematics/fixed-map/complete_critical_clock_profile.md): связь сверхмалых зазоров со всеми сверхгейзенберговскими знаковыми окнами и строгая отрицательная оценка целых полос выше единичного критического времени. Масса остатка не вычислена.

## Состояние вкратце

### Текущая математическая граница

- **Исходная фиксированная карта.** [Безусловное статическое сравнение](mathematics/fixed-map/native_unconditional_static_scattering_signed_positive_transfer.md) сохраняет полную знаковую каноническую статистику и нормированный положительный планковский след Абеля с аддитивной ошибкой $o(1)$ без предположения о микроскопическом подсчёте. [Унитарная аппроксимация с фиксированной памятью](mathematics/fixed-map/native_fixed_memory_static_polar_transfer.md) сохраняет обе оценки при числе внутренних шагов, не зависящем от $N$. Стационарный вклад известен; нестационарный внешний след остаётся открытым.
- **Положительная спектральная геометрия.** [Критерий фиксированной диагональной области](mathematics/fixed-map/native_positive_abel_microscopic_coherent_detector.md) и [статическая внешняя инъекция](mathematics/fixed-map/native_broad_controllability_and_micro_injection_abel_reduction.md) выделяют эквивалентный положительный нестационарный отклик. Его резкая верхняя оценка и более тонкий знаковый предел — разные задачи. [Гейзенберговский критерий наблюдаемости](mathematics/fixed-map/heisenberg_observation_frame_microscopic_counting_criterion.md) даёт условный механизм подсчёта; точная арифметическая конструкция относится к невозмущённой карте. [Адаптивная несжимаемость на всех временах](mathematics/fixed-map/native_actual_all_clock_adaptive_sparse_incompressibility.md) даёт исчезновение апертурного детектора второго порядка и сверхлинейный ранг участия, но не полный спектральный счёт.
- **Динамические и квантовые механизмы.** [Расфазирование физических киков](mathematics/fixed-map/native_quantitative_full_bare_charge_kick_dephasing.md) и [сокращение малых классов суммарных хорд](mathematics/fixed-map/native_uniform_small_total_chord_coset_cancellation.md) дают оценки когерентных секторов, включая все хорды низкого порядка без усреднения по времени. [Арифметическая неопределённость](mathematics/fixed-map/native_all_date_commutant_mixed_harmonics.md) и [антиконцентрация квантовых сумм генераторов](mathematics/fixed-map/native_quantitative_moving_date_quantum_generator_sum_anticoncentration.md) дают переносимые спектральные оценки. Более ранние результаты о [коллективной компактности](mathematics/fixed-map/native_collective_compactness_regular_energy_transitions.md) и [граничных гармониках](mathematics/fixed-map/native_coherent_polynomial_kick_harmonic_sandwich_and_boundary_budget.md) остаются вспомогательными. Несбалансированный когерентный вклад высокого порядка открыт. Подробности в [исследовательской записи](RESEARCH.md).
- **Адаптивные оценки знаковых повторений.** [Количественные оценки аффинных блоков и сокращение высоких инноваций на фиксированных лагах](mathematics/fixed-map/native_adaptive_threshold_quantitative_affine_and_innovation.md) действуют при произвольно медленно растущем пороге до фиксированной степени размера. Множество исключительных низких цветов может расти произвольно медленно; их полный вклад и когерентный диффузный остаток не оценены. [Теорема о сглаженном анизотропном весе](mathematics/fixed-map/native_flattened_escape_weight_all_innovation_loglog_density.md) для одношаговых переходов исключает все низкие и высокие инновации и полилогарифмические группы при явно убывающей обратно-логарифмической плотности, без исключительных низких цветов. [Взвешенная теорема памяти для фиксированных лагов](mathematics/fixed-map/native_flattened_escape_weight_all_fixed_lag_inverse_log.md) переносит эту скорость на заданные конечные семейства положительных лагов и связных аффинных шаблонов, совместно с событиями посещения вершин фиксированной плотности. Убывающая плотность для неограниченных вершин и полный немаркированный след остаются открытыми. [Тензорное обобщение](mathematics/fixed-map/native_tensor_flattened_inverse_log_all_fixed_lag_recurrence.md) охватывает также векторно-аффинные повторения каждого фиксированного чётного момента следа, не вычисляя полный момент. [Открытый класс гамильтонианов с ограниченной полосой Фурье](mathematics/fixed-map/open_bandlimited_analytic_hamiltonian_class_flattened_recurrence.md) сохраняет эти оценки за пределами конкретного генератора при неизменных гомологии карты и арифметической башне. [Вычислимый график вершинных повторений](mathematics/fixed-map/native_computable_vertex_recurrence_effective_fixed_lag.md) даёт вычислимый убывающий порог для чисто вершинных событий; элементарная явная скорость не доказана.
- **Спектральная геометрия и слабый шум.** [Микроскопическая неопределённость генератора](mathematics/fixed-map/native_microscopic_energy_window_quantum_uncertainty.md) и [исключение фаз на полной апертуре](mathematics/fixed-map/native_full_aperture_planck_commutator_adjacent_phase_exclusion.md) дают строгие спектральные оценки. [Полное смешивание шумового следа](mathematics/fixed-map/native_logarithmic_block_energy_observability_quantum_union_gaussian_noise.md) доказано при $N^3\sigma^2/\log^2N\to\infty$, а [положительный пуассоновский перенос](mathematics/fixed-map/native_weak_gaussian_positive_poisson_relative_good_pair_transport.md) контролирует локализованные спектры со слабым шумом. Полный немаркированный подсчёт пар не получен.
- **Фазовая жёсткость на планковском масштабе.** [Устойчивость с учётом локальной плотности](mathematics/fixed-map/native_crowding_weighted_planck_canonical_stability_and_smooth_angle_transport.md) даёт точные условия переноса. Сравнительные спектры сохраняют все собственные векторы исходной карты, но планковские возмущения могут изменить статистику. Поэтому приближённого соответствия и законов собственных векторов недостаточно для контроля исходных фаз.
- **Ансамбль диагональных фаз.** [Теорема о главных минорах](mathematics/fixed-map/native_annealed_principal_minor_subexponential_via_eulerian_clusters_zero_free.md) учитывает и редкие маски. [Дробные обратные детерминантные моменты](mathematics/fixed-map/native_fractional_inverse_determinant_annealed_radial_bound.md) и [удвоение эффективного ранга фазового отклика](mathematics/fixed-map/native_quantitative_double_rank_phase_cluster_transversality.md) дают частичный контроль обратного детерминанта и трансверсальность изолированных кластеров. Эти ансамблевые теоремы не вычисляют фиксированную физическую фазу.
- **Арифметика и общие механизмы.** [Точная нерезонансность парных и тройных произведений фаз Флоке](mathematics/fixed-map/native_actual_floquet_pair_triple_product_nonresonance.md) даёт долгосрочные моменты до шестого порядка, не оценку щелей на гейзенберговском масштабе. [Общий шумовой резонансный закон](mathematics/fixed-map/general_analytic_hyperbolic_torus_simultaneous_gaussian_noise_and_sharp_threshold.md) является отдельной теоремой с классическим пределом.

Все более ранние результаты, области применимости и доказательства сохранены в [хронологии исследований](RESEARCH.md), [указателе результатов](RESULTS.md) и [реестре утверждений](record/claim_registry.md).

<!-- BEGIN GENERATED: front page registry snapshot (render_status.py). Do not edit by hand. -->

**2007 зарегистрированных утверждений; последний TRACE: BGS-TRACE-2070.**
Доказано в заявленном объёме: 1936; на проверке: 4; условных: 24; открытых: 42; опровергнутых: 1.

Центральные задачи: BGS-BGS-001 — **open**; BGS-TRACE-005 — **open**.

### Последние зарегистрированные TRACE

Ниже — точные названия из англоязычного реестра, а не утверждение о доказанности всей программы. Ссылка ведёт на канонический источник; ограничения приведены в реестре.

| ID | Результат | Статус |
|---|---|---|
| [BGS-TRACE-2070](mathematics/fixed-map/deterministic_reciprocal_gamma_diffuse_rigidity_all_shapes.md) | All fixed reciprocal-Gamma shape parameters: diffuse-limit rigidity and pure atomicity below shape one, with finite reference separation | proved |
| [BGS-TRACE-2069](mathematics/fixed-map/deterministic_inverse_exponential_diffuse_rotation_orbit_gap.md) | Universal diffuse-limit rotation-orbit rigidity and uniform finite-observable separation for deterministic reciprocal-exponential measures | proved |
| [BGS-TRACE-2068](mathematics/fixed-map/native_random_vector_cmv_early_gaussian_and_terminal_entropy.md) | Native fixed-prefix Verblunsky Gaussian limit and deterministic inverse-secular entropy concentration with full complex mirror duality | proved |
| [BGS-TRACE-2067](mathematics/fixed-map/fixed_shape_sharp_half_prefix_reconstruction.md) | Sharp half-prefix identifiability of rotated fixed spectral shapes and exact OPUC filtration obstruction | proved |
| [BGS-TRACE-2066](mathematics/fixed-map/native_imprimitive_force_profile_complete_deletion.md) | Complete signed deletion of imprimitive actual clean liftable force profiles, including primitive offsets | proved |
| [BGS-TRACE-2065](mathematics/fixed-map/native_regular_action_extensive_prouhet_phase_resonance.md) | Actual source-typical extensive Prouhet near-energy-resonant occupation profiles at Heisenberg clocks | proved |
| [BGS-TRACE-2064](mathematics/fixed-map/native_complete_clean_force_signed_cancellation.md) | Complete native clean liftable physical force profile signed cancellation and full far square-energy suppression | proved |
| [BGS-TRACE-2063](mathematics/fixed-map/native_dense_temporal_repetition_signed_deletion.md) | Uniform actual dense temporal repeated-offset signed deletion, shifted near cosets, and interlaced pair-only record classes | proved |
| [BGS-TRACE-2062](mathematics/fixed-map/native_full_padic_trace_divided_power_obstruction.md) | Exact full native normalized 41-adic trace ideals, divided-power coefficient congruences and cyclic time-depth refinement | proved |
| [BGS-TRACE-2061](mathematics/fixed-map/native_coupled_autocorrelation_superplanck_obstruction.md) | Near-native operator completions with entire signed-history autocorrelation stability yet incompatible canonical limits | proved |
| [BGS-TRACE-2060](mathematics/fixed-map/native_full_vector_closed_history_logarithmic_design.md) | Logarithmic-clock balanced design for exact native closed full-vector Weyl histories and multiple gauge anchors | proved |
| [BGS-TRACE-2059](mathematics/fixed-map/native_fixed_integer_weight_one_axis_gap_candidate.md) | Uniform native one-axis quantum exact-character gap for arbitrary fixed nonzero integer weights | proved |
| [BGS-TRACE-2058](mathematics/fixed-map/native_mixed_one_axis_character_gap_candidate.md) | Actual mixed-tape-sign one-axis constant quantum gap via literal second-jet phase splitting | proved |
| [BGS-TRACE-2057](mathematics/fixed-map/native_full_character_history_signed_autocorrelation.md) | Actual complete signed history autocorrelations and exponential absolute mass cancellation on Heisenberg windows | proved |
| [BGS-TRACE-2056](mathematics/fixed-map/native_adjacent_offset_constant_gap_and_quadratic_log_pulse.md) | Constant actual augmented residual-alphabet quantum gap and quadratic-logarithmic exact closed pulse, with weighted polynomial three-observer upgrade | proved |
| [BGS-TRACE-2055](mathematics/fixed-map/general_symplectic_torus_exact_character_gap.md) | General symplectic torus exact-character quantum gap criterion in arbitrary fixed dimension with explicit Fourier anchor families | proved |

[Все статусы и границы](STATUS.md) · [полный реестр](record/claim_registry.md) · [хронология](record/claim_ledger.md).

<!-- END GENERATED: front page registry snapshot (render_status.py) -->

## Основные результаты программы

В таблице выделены опорные механизмы, а не набор утверждений, вместе доказывающих BGS. Последующие продвижения отражаются в автоматически обновляемом списке выше и [полном указателе теорем](mathematics/results.md).

| Направление | Что установлено в указанном объёме | Оставшаяся граница |
|---|---|---|
| Конечная арифметика исходной карты | [Четырёхтактовое разделение при $41^{33}$ (BGS-TRACE-834)](mathematics/fixed-map/physical_native_41_n33_full_four_clock_form_factor.md), [строгие ранние знаковые дефициты (BGS-TRACE-1107)](mathematics/fixed-map/n33_early_signed_and_undressed_deficit.md) | Явные конечные размерности, не бесконечная последовательность. |
| Знаковая интерференция | [Прямой вклад большинства совпадений (BGS-TRACE-983)](mathematics/fixed-map/native_position_direct_majority_union.md), [знаковое решето (BGS-TRACE-1018)](mathematics/fixed-map/native_all_start_position_mobius_sieve.md), [снятие зарядов (BGS-TRACE-1037)](mathematics/fixed-map/native_fine_block_all_cycle_charge_removal.md) | Полный незаряженный знаковый остаток не вычислен. |
| Жёсткость исходной карты | [Конечные исключения гамильтоновых наблюдений (BGS-TRACE-1095)](mathematics/fixed-map/actual_hamiltonian_delay_finite_exceptions.md), [обратнологарифмический зазор коммутанта (BGS-TRACE-1108)](mathematics/fixed-map/native_logarithmic_hamiltonian_commutant_gap.md) | Количественные ограничения на эхо и точные корни; сам скалярный след раннего возврата не оценён. |
| Взвешенные фазовые разности | [Равномерно положительная абсолютно непрерывная компонента из энтропии (BGS-TRACE-1104)](mathematics/fixed-map/native_kinetic_gap_uniform_ac_entropy.md) | Слабые пределы гамильтоновых мер в собственных состояниях, не невзвешенные микроскопические промежутки. |
| Геометрия Вейля и уход массы | [Точные порядки моментов (BGS-TRACE-1027)](mathematics/fixed-map/native_vertical_caustic_weyl_moments.md), [двусторонний уход за степенные радиусы (BGS-TRACE-1106)](mathematics/fixed-map/native_two_sided_polynomial_chord_escape.md) | Не контролируется весь остаток на субстепенных масштабах и полный знаковый возврат. |
| Двухходовой спектральный транспорт | [Точное сравнение знакового и двухходового дефицитов (BGS-TRACE-1098)](mathematics/fixed-map/native_opposite_record_negative_gap_and_twohop_deficit.md) | Сравнение с собственным конечным максимумом, а не с CUE; раннее знаковое эхо остаётся открытым. |
| Восстановление корней Пелля | [Точная алгебраическая жёсткость генератора (BGS-TRACE-1092)](mathematics/fixed-map/exact_algebraic_native_pell_root_lift_rigidity.md), [барьер восстановления из свёрнутых фаз (BGS-TRACE-1089)](mathematics/fixed-map/exact_native_pell_lift_barrier_and_intertwiner.md) | Точная жёсткость не означает устойчивости при произвольной близости степенных данных; сравнительная модель ненативна. |
| Обобщение за пределы исходного символа | [Открытый класс аналитических отображений (BGS-TRACE-1111)](mathematics/fixed-map/open_analytic_cat_observation_entropy_weyl_class.md) | Теоремы наблюдений, жёсткости и взвешенных строк распространяются на открытое семейство и все большие нечётные размерности; ни BGS, ни арифметика Пелля не переносятся. |

Полная программа охватывает арифметику конечных полей и Пелля, когомологии резонансов, полуклассический анализ, операторы Вейля и Шура, спектральный транспорт, факториальные совместные следы и формально проверенную конечную арифметику. Канонические доказательства доступны через [тематический атлас корпуса](docs/corpus_atlas.md).

## Три восстановленных аналитических результата

Более ранние самодостаточные результаты, восстановленные и проверенные внутри проекта: [BGS-TRACE-053](mathematics/trace-bridge/max_entry_phase_channel.md) — фазовая память при повторном использовании фаз; [BGS-TRACE-054](mathematics/trace-bridge/sharp_inner_jet.md) — оптимальные струи матричных внутренних функций; [BGS-TRACE-056](mathematics/trace-bridge/phase_channel_real_flow.md) — нормально поглощаемый скалярный транспорт. Их следует отличать от предела исходного фиксированного отображения.

## Другие результаты и оставшийся разрыв

В программе чётко разделены:

- **Аналитические результаты:** строгие доказательства внутри проекта для заданных предположений; конечные и частичные секторы сохраняют свои ограничения.
- **Конечные проверки:** вычислительные и арифметические сертификаты конкретных размерностей или тождеств. Сами по себе они не доказывают асимптотику.
- **Условные сведения и сравнительные модели:** точные описания того, что даст дополнительная оценка, и какие предположения недостаточны.
- **Открытые задачи:** [BGS-BGS-001](mathematics/fixed-map/fixed_map_resolvent_frontier.md) и [BGS-TRACE-005](mathematics/open_questions.md). Главный барьер — полный знаковый остаток на масштабе Гейзенберга.

Статусы регулируются [иерархией источников](SOURCE_OF_TRUTH.md). [Ноябрьская версия обзора](https://github.com/ChurilovMaksim/BGS/blob/aad4845d27d581c1e3db5641aaafa08bfbd8099b/README.ru.md) сохранена как датированный исторический срез, а не описание текущего состояния.

## Маршруты чтения

| Задача читателя | Начать здесь |
|---|---|
| Понять модель и центральную задачу | [Математическое введение](docs/reader_guide.ru.md), [канонический парный тест](mathematics/open_questions.md#canonical-two-point-test) |
| Следить за научным фронтиром | [Обзор исследования](RESEARCH.md), [результаты](RESULTS.md), [реестр](record/claim_registry.md) |
| Прочитать самостоятельное изложение | [Монография](manuscript/monograph/BGS_standalone_edition.pdf), [описание редакций](manuscript/README.md) |
| Изучить доказательства и зависимости | [Атлас доказательств](docs/corpus_atlas.md), [граф зависимостей](record/scientific_dependency_graph.md), [указатель теорем](mathematics/results.md) |
| Воспроизвести или рецензировать результат | [Воспроизводимость](REPRODUCE_unified.md), [проверки](computations/README.md), [правила рецензирования](REVIEWING.md), [литература и приоритет](literature/README.md) |

## Карта репозитория

- **[mathematics/](mathematics/README.md)** — канонические доказательства; **[record/](record/README.md)** — реестр, зависимости и журнал утверждений.
- **[computations/](computations/README.md)** — воспроизводимые проверки и генерируемая навигация; **[formalization/](formalization/README.md)** — Lean в указанном объёме.
- **[manuscript/](manuscript/README.md)** — развиваемая научная рукопись и отдельная читательская редакция.
- **[evidence/](evidence/README.md)** — датированные подтверждения проверок; **[literature/](literature/README.md)** — первоисточники и проверка приоритета.
- **[docs/](docs/editorial_guide.md)** — научная навигация; **[papers/](papers/README.md)** — возможные самостоятельные публикации, а не поданные статьи.

## Как воспроизвести

    pip install -r requirements.txt
    python computations/verification/scientific_registry_audit.py
    python computations/verification/repository_audit.py
    python computations/maintenance/render_status.py --check
    python computations/maintenance/render_results.py --check
    python computations/maintenance/render_claim_registry.py --check
    python -m unittest discover -s computations/maintenance/tests
    (cd formalization && lake build Bgs)
    python computations/maintenance/build_unified_manuscript.py --engine auto --output-dir out

См. [полное руководство](REPRODUCE_unified.md) и [текущие проверки Actions](https://github.com/ChurilovMaksim/BGS/actions?query=branch%3Amain). Внутренняя рецензия, CI, формализация конечных лемм и воспроизводимые вычисления — разные виды подтверждения. Успешная сборка не означает внешнего рецензирования.

## Чтение, воспроизведение и цитирование

[Научная рукопись](manuscript/README.md) — развиваемое полное изложение накопленной математики. [Самостоятельная монография](manuscript/monograph/BGS_standalone_edition.pdf) — отдельная читательская редакция. Ни одна не представляется завершённым доказательством BGS. Метаданные цитирования — в [CITATION.cff](CITATION.cff), архивные версии — по [концептуальному DOI Zenodo](https://doi.org/10.5281/zenodo.23919483). По возможности цитируйте конкретный результат и версию. Опубликованный снимок от 24 декабря 2026 года: [research-2026.11.3](https://doi.org/10.5281/zenodo.25587325).

[Исправления](ERRATA.md) · [Источники истины](SOURCE_OF_TRUTH.md) · [Участие](CONTRIBUTING.md) · [Рецензирование](REVIEWING.md) · [Лицензии](LICENSE_POLICY.md)

Код распространяется под MIT, научные тексты, рукопись и данные — под CC BY 4.0 в соответствии с [политикой лицензирования](LICENSE_POLICY.md). ИИ применялся как инструмент исследования, работы с репозиторием, редактирования и проверки; статус в реестре не гарантирует внешнего признания, научного приоритета или новизны.
