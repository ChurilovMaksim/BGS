# BGS: арифметический квантовый хаос и спектральная универсальность

*Исследовательская программа Максима Чурилова для одного фиксированного квантового отображения.*

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.23919483.svg)](https://doi.org/10.5281/zenodo.23919483)
[![Проверки](https://github.com/ChurilovMaksim/BGS/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/ChurilovMaksim/BGS/actions/workflows/ci.yml)
[![Рукопись](https://img.shields.io/badge/research-manuscript-blue)](manuscript/BGS_unified.pdf)

[English](README.md) · [Научная рукопись](manuscript/BGS_unified.pdf) · [Самостоятельная монография](manuscript/monograph/BGS_standalone_edition.pdf) · [Результаты](RESULTS.md) · [Реестр утверждений](record/claim_registry.md) · [Открытые задачи](mathematics/open_questions.md) · [Атлас корпуса](docs/corpus_atlas.md)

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

Основная башня текущего парного теста — $N=41^n$, с буквальной фиксированной связью и нулевой граничной характеристикой. Все соглашения закреплены в [каноническом определении модели](mathematics/fixed-map/fixed_map_resolvent_frontier.md). Эталон — круговой унитарный ансамбль (CUE), для которого средний квадрат следа степени равен $\min(m,N)$, а микроскопический предельный процесс — Sine₂.

Ближайшая количественная цель — полный канонический форм-фактор

$$
w(t)=16(1-4|t-3/2|)_+^2,\qquad
V_N=\frac{1}{N^2}\sum_{m\ge1}w(m/N)|\mathrm{Tr}\,U_N^m|^2
\longrightarrow\frac{8}{3}.
$$

Выделенный линейный вклад имеет предел $4$; остальная знаковая сумма должна была бы стремиться к $-4/3$. Ни предел полного $V_N$, ни более сильное факториальное сравнение следов всех порядков пока не доказаны. Слабый закон Sine₂ является отдельным утверждением со своими условиями равномерной интегрируемости.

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

- **Исходная карта, критическая маркировка.** [Полное устранение модульной маркировки](mathematics/fixed-map/native_complete_critical_modular_mark_removal_common_caustic_joining.md) доказывает совпадение компенсированной критически маркированной и исходной канонической величин с ошибкой o(1) без гипотезы о локальном числе зазоров. [Точный квантовый порог Шаттена](mathematics/fixed-map/native_sharp_quantum_innovation_schatten_threshold_and_portable_collapse.md) устанавливает переход при p=3; [явная классификация каустик и тонкий эхосектор](mathematics/fixed-map/native_explicit_caustic_fibres_and_all_clock_thin_echo_transfer.md) дают независимое объяснение устранения первой маркировки. Оставшийся исходный вклад пока не вычислен.
- **Исходная карта, интерференция траекторий.** [Совпадающие и почти циклически совпадающие модульные инновации](mathematics/fixed-map/native_modular_innovation_matched_mixing_and_cyclic_near_pairing.md), [полное исключение редких обёрнутых переходов](mathematics/fixed-map/native_full_chart_net_deck_and_sparse_nonlinear_jump_signed_deletion.md) и [строго субкубическая оценка ранга Green-оператора](mathematics/fixed-map/native_strict_subcubic_actual_hard_green_density_uniformization.md) контролируют конкретные большие секторы. Знаковая интерференция принципиально разных длинных возвратов остаётся открытой.
- **Общий шумовой спектральный закон.** [Теорема о совместном гауссовом шумовом пределе](mathematics/fixed-map/general_analytic_hyperbolic_torus_simultaneous_gaussian_noise_and_sharp_threshold.md) и [полный количественный детерминант](mathematics/fixed-map/general_full_noisy_fredholm_determinant_quantitative_trace_and_poisson_relaxation.md) описывают кратности всех ненулевых классических резонансов при указанном масштабе исчезающего шума. Это отдельная теорема, не решение исходной задачи без шума.
- **Барьер точности.** [Критическая спектральная геометрия](mathematics/fixed-map/native_critical_modular_mark_spectral_geometry_and_occupancy_abel_transfer.md) контролирует радиальный и относительный локальный угловой перенос, но не абсолютное микроскопическое число пар. [Двустороннее спектральное сравнение](mathematics/fixed-map/native_two_way_canonical_spectral_jitter_rounding_obstruction.md) доказывает, что неизменные собственные векторы и ведущая коротковременная динамика совместимы с разными каноническими величинами; сравнение не подменяет исходную карту.

- **Исходный базис гамильтониана.** [Точная мезоскопическая восприимчивость энергии](mathematics/fixed-map/native_transverse_generator_flow_mixing_exact_mesoscopic_susceptibility.md) имеет классический предел. [Неопределённость микроскопических энергетических окон](mathematics/fixed-map/native_microscopic_energy_window_quantum_uncertainty.md) охватывает критические энергии, а [исключение фаз на полной апертуре](mathematics/fixed-map/native_full_aperture_planck_commutator_adjacent_phase_exclusion.md) даёт равномерный зазор на фиксированной планковской полосе коммутатора. [Точная нерезонансность парных и тройных произведений собственных фаз](mathematics/fixed-map/native_actual_floquet_pair_triple_product_nonresonance.md) даёт моменты до шестого порядка при предельном времени первым, не оценку микроскопических гейзенберговских зазоров. [Нестационарные мониторы на полной апертуре](mathematics/fixed-map/native_full_planck_energy_difference_hard_soft_monitor_near_alignment.md) дают экспоненциальное затухание жёстко ограниченного следа и количественный шумовой коридор, не безшумный результат. [Полный микроскопический гауссов шумовой след](mathematics/fixed-map/native_logarithmic_block_energy_observability_quantum_union_gaussian_noise.md) сходится при $N^3\sigma^2/\log^2N\to\infty$; снятие физического шума остаётся открытым. [Слабошумовой радиальный и угловой перенос](mathematics/fixed-map/native_weak_gaussian_bulk_spectral_matching_radial_large_deviation_count.md) даёт соответствие полного спектра и степенную оценку числа радиальных исключений, не микроскопическое число пар. [Ансамблевый закон главных миноров](mathematics/fixed-map/native_annealed_principal_minor_subexponential_via_eulerian_clusters_zero_free.md) субэкспоненциален с учётом редких масок; [локализованный перенос](mathematics/fixed-map/native_critical_weak_noise_localized_trace_transfer_balanced_pairs.md) включает фактические соседние углы, а не полный немаркированный закон. [Сравнение с изменёнными фазами](mathematics/fixed-map/native_structural_gap_near_actual_simple_cluster_obstruction.md) показывает, что качественные законы собственных векторов и малая операторная погрешность не определяют немаркированное значение; это не исходная карта.
- **Конструктивная когерентная компенсация.** [Эйлеровы перестроения с равными рёбрами](mathematics/fixed-map/native_eulerian_equal_edge_exponential_forced_coherent_compensation.md) обеспечивают противоположные экспоненциальные вклады даже при равных занятостях. [Глобальное переключение хорд](mathematics/fixed-map/native_global_chord_switch_extensive_long_rewire_compensation.md) выделяет части масштаба не менее $\exp(cN/\log^2 N)$ внутри конкретного однократно подсчитанного семейства с исчезающей полной суммой. [Целочисленная хордовая детерминантная формула](mathematics/fixed-map/native_integer_chord_determinant_dense_fixed_system_compensation.md) точно сокращает плотные переключения при сколь угодно коротких участках; [произвольные перестановочные сертификаты](mathematics/fixed-map/native_general_permutation_short_segment_hamiltonian_copy_network_decay.md) и [очереди с малым средним обходом](mathematics/fixed-map/native_fully_changed_forward_low_winding_queue_canonical_cancellation.md) расширяют охват за пределы инволюций. Полная компенсированная статистика остаётся открытой. [Конечная временная генерация](mathematics/fixed-map/native_arbitrary_nonreverse_fully_changed_finite_order_scalar_network_decay.md) устраняет зависимость от ширины для полностью изменённых необратных сертификатов; [смешанные очереди с малым средним обходом](mathematics/fixed-map/native_fully_changed_mixed_signed_earliest_generation_queue.md) контролируют плотное структурированное семейство. [Равномерное индивидуальное сокращение](mathematics/fixed-map/native_uniform_all_nonidentity_genuine_permutation_certificate_exponential_decay.md) доказано для каждого подлинно изменённого перестановочного сертификата; [точное дробное разбиение занятостей](mathematics/fixed-map/native_exact_occupation_positional_weighted_partition_volterra_contraction.md) устраняет неоднозначность множества позиционных соответствий. Полная компенсация оставшегося факториального семейства открыта.
- **Граница фазовой проекции.** [Точное усреднение независимых фаз](mathematics/fixed-map/native_independent_phase_equal_occupation_factorial_spectral_bound.md) выделяет вклад равных занятостей и ограничивает его взвешенную интенсивность, но не подменяет исходную фиксированную фазу.

- **Динамика в исходном базисе гамильтониана.** [Равномерная одноступенчатая сингулярная щель](mathematics/fixed-map/native_uniform_kick_basis_markov_singular_gap_normalized_commutators.md) даёт независимое от размерности сжатие и смешивание истинной матрицы переходов за логарифмическое время. [Полиномиальный контроль переходов](mathematics/fixed-map/native_uniform_polynomial_kick_eigenbasis_overlap_critical_rails.md) охватывает все энергии, включая критические. [Микроскопический гауссов закон некогерентных энергий](mathematics/fixed-map/native_incoherent_closed_path_gaussian_and_microscopic_energy_local_limit.md) распространяется на открытые мосты и энергетически локализованные когерентные общие блоки; полный некогерентный след стремится к единице.
- **Полные когерентные сокращения в точно заданных классах.** Вклад циклических сдвигов равен 4 в канонической нормировке. [Обращённые циклы](mathematics/fixed-map/native_kick_basis_irreversibility_and_complete_reversed_cycle_cancellation.md), [перестановки длинных участков](mathematics/fixed-map/native_long_oriented_segment_rewiring_signed_cancellation.md), [близкие циклы с положительной долей несовпадений](mathematics/fixed-map/native_uniform_polynomial_kick_eigenbasis_overlap_critical_rails.md) и [плотные модульные перестановки](mathematics/fixed-map/native_higher_tensor_synchronized_multiset_and_dense_modular_rewiring_union.md) дают исчезающий полный различный вклад в указанных диапазонах. Для высших синхронных моментов вычислено перестановочное инвариантное плато. [Петлевая иерархия](mathematics/fixed-map/native_kick_basis_cross_alignment_overlap_rank_loop_hierarchy.md) сохраняет настоящие укороченные спектральные следы; для предсказания CUE полный оставшийся вклад должен стремиться к $-4/3$. [Неравномерное разбиение на растущее число рядов](mathematics/fixed-map/native_all_clock_growing_order_staggered_dense_column_union.md) устраняет плотный класс на всех временах без ограничения делимости при положительной доле исключений. [Граница охвата](mathematics/fixed-map/native_global_occupation_modular_coverage_combinatorial_barrier.md) строго объясняет, почему по числу такие классы не охватывают произвольные глобальные занятости.
- **Арифметика и фазовое разрешение.** [Точная жёсткость пар и троек энергий](mathematics/fixed-map/native_generator_all_41_power_two_occupation_rigidity.md) доказана на всей башне степеней 41, [сравнения для произвольной степени](mathematics/fixed-map/native_generator_arbitrary_degree_base_histogram_congruences.md) ограничивают все линейные зависимости на высших уровнях. [Конечная теорема Галуа для 1681](mathematics/fixed-map/native_finite_1681_galois_projective_torus.md) расширяет качественный закон долгого времени. [Наблюдение двух связей](mathematics/fixed-map/native_cross_coupling_hamiltonian_observation_gap_twisted_markov_dephasing.md) и [критическая дефазировка](mathematics/fixed-map/native_kick_basis_spectral_arc_escape_and_complete_critical_dephasing_removal.md) дают фазочувствительные механизмы, но не вычисляют исходное немаркированное значение.

Все более ранние результаты и доказательства сохранены в [хронологии исследований](RESEARCH.md), [указателе результатов](RESULTS.md) и [реестре утверждений](record/claim_registry.md).

<!-- BEGIN GENERATED: front page registry snapshot (render_status.py). Do not edit by hand. -->

**1482 зарегистрированных утверждений; последний TRACE: BGS-TRACE-1418.**
Доказано в заявленном объёме: 1390; на проверке: 24; условных: 25; открытых: 42; опровергнутых: 1.

Центральные задачи: BGS-BGS-001 — **open**; BGS-TRACE-005 — **open**.

### Последние зарегистрированные TRACE

Ниже — точные названия из англоязычного реестра, а не утверждение о доказанности всей программы. Ссылка ведёт на канонический источник; ограничения приведены в реестре.

| ID | Результат | Статус |
|---|---|---|
| [BGS-TRACE-1418](mathematics/fixed-map/native_quantitative_weak_gaussian_relative_poisson_corridor.md) | Quantitative relative Poisson corridor at growing weak noise | proved |
| [BGS-TRACE-1417](mathematics/fixed-map/native_fractional_inverse_determinant_annealed_radial_bound.md) | Fractional inverse determinant moment and the radial annealed bound | proved |
| [BGS-TRACE-1416](mathematics/fixed-map/native_structural_gap_near_actual_simple_cluster_obstruction.md) | Sparse-mask norm control and a near-actual eigenphase cluster obstruction | proved |
| [BGS-TRACE-1415](mathematics/fixed-map/native_weak_gaussian_positive_poisson_relative_good_pair_transport.md) | Positive relative Poisson transport at the weak physical noise width | proved |
| [BGS-TRACE-1414](mathematics/fixed-map/native_critical_weak_noise_localized_trace_transfer_balanced_pairs.md) | Critical weak-noise localized trace transfer on balanced actual Floquet pair relations | proved |
| [BGS-TRACE-1413](mathematics/fixed-map/native_physical_rotation_fractional_positional_distribution.md) | Positional distribution of the physical cyclic rotations | proved |
| [BGS-TRACE-1412](mathematics/fixed-map/native_annealed_principal_minor_subexponential_via_eulerian_clusters_zero_free.md) | Annealed principal minors and a zero-free Eulerian cluster bound | proved |
| [BGS-TRACE-1411](mathematics/fixed-map/native_eulerian_graph_contraction_same_mask_free_projection_principal_minors.md) | Eulerian graph contractions and common-mask free principal compressions | proved |
| [BGS-TRACE-1410](mathematics/fixed-map/native_weak_gaussian_bulk_spectral_matching_radial_large_deviation_count.md) | Weak Gaussian whole-spectrum angular matching and polynomial radial concentration | proved |
| [BGS-TRACE-1409](mathematics/fixed-map/native_logarithmic_block_energy_observability_quantum_union_gaussian_noise.md) | Squared logarithmic block energy observability and sharper microscopic Gaussian trace threshold | proved |
| [BGS-TRACE-1408](mathematics/fixed-map/native_exact_occupation_positional_weighted_partition_volterra_contraction.md) | Exact global occupation positional fractional partition and controlled inverse-factorial cancellation weight | proved |
| [BGS-TRACE-1407](mathematics/fixed-map/native_uniform_all_nonidentity_genuine_permutation_certificate_exponential_decay.md) | Uniform exponential cancellation of every genuine nonidentity positional permutation certificate | proved |
| [BGS-TRACE-1406](mathematics/fixed-map/native_regular_planck_energy_count_hybrid_near_rotation_union.md) | Regular microscopic energy-bin count and complete once-counted hybrid near-rotation union | proved |
| [BGS-TRACE-1405](mathematics/fixed-map/native_gaussian_hamiltonian_noise_complete_trace_microscopic_threshold.md) | Complete microscopic Gaussian Hamiltonian noisy trace and qualitative enhanced mixing | proved |
| [BGS-TRACE-1404](mathematics/fixed-map/native_arbitrary_nonreverse_fully_changed_finite_order_scalar_network_decay.md) | Fully changed arbitrary nonreverse finite temporal scalar network cancellation | proved |
| [BGS-TRACE-1403](mathematics/fixed-map/native_fully_changed_mixed_signed_earliest_generation_queue.md) | Fully changed mixed signed low-mean-displacement temporal queue cancellation | proved |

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

[Научная рукопись](manuscript/BGS_unified.pdf) — развиваемое полное изложение накопленной математики. [Самостоятельная монография](manuscript/monograph/BGS_standalone_edition.pdf) — отдельная читательская редакция. Ни одна не представляется завершённым доказательством BGS. Метаданные цитирования — в [CITATION.cff](CITATION.cff), архивные версии — по [концептуальному DOI Zenodo](https://doi.org/10.5281/zenodo.23919483). По возможности цитируйте конкретный результат и версию. Опубликованный снимок от 24 декабря 2026 года: [research-2026.11.3](https://doi.org/10.5281/zenodo.25587325).

[Исправления](ERRATA.md) · [Источники истины](SOURCE_OF_TRUTH.md) · [Участие](CONTRIBUTING.md) · [Рецензирование](REVIEWING.md) · [Лицензии](LICENSE_POLICY.md)

Код распространяется под MIT, научные тексты, рукопись и данные — под CC BY 4.0 в соответствии с [политикой лицензирования](LICENSE_POLICY.md). ИИ применялся как инструмент исследования, работы с репозиторием, редактирования и проверки; статус в реестре не гарантирует внешнего признания, научного приоритета или новизны.
