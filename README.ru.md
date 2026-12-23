# BGS: арифметический квантовый хаос и спектральная универсальность

*Исследовательская программа Максима Чурилова для одного фиксированного квантового отображения.*

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.23919483.svg)](https://doi.org/10.5281/zenodo.23919483)
[![Проверки](https://github.com/ChurilovMaksim/BGS/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/ChurilovMaksim/BGS/actions/workflows/ci.yml)
[![Рукопись](https://img.shields.io/badge/research-manuscript-blue)](manuscript/BGS_unified.pdf)

[English](README.md) · [Научная рукопись](manuscript/BGS_unified.pdf) · [Самостоятельная монография](manuscript/monograph/BGS_standalone_edition.pdf) · [Результаты](RESULTS.md) · [Реестр утверждений](record/claim_registry.md) · [Открытые задачи](mathematics/open_questions.md) · [Атлас корпуса](docs/corpus_atlas.md)

## О чём гипотеза

Гипотеза Бохигаса — Джаннони — Шмита связывает локальную статистику квантовых спектров хаотических систем с универсальными законами теории случайных матриц. В этой работе изучается одно явно заданное нелинейное возмущение квантования гиперболического автоморфизма тора, где арифметические возвраты и квантовая интерференция рассматриваются в рамках одной модели.

Цель — строгий ответ именно для **неизменённого детерминированного отображения**, в том числе на масштабе времени Гейзенберга, а не для ансамбля случайных фаз. Гипотеза BGS при фиксированной связи и полное знаковое сравнение следов остаются открытыми. Репозиторий содержит доказательства вспомогательных результатов, точные конечные сертификаты, условные утверждения и контрпримеры к недостаточным стратегиям доказательства.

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

## Состояние вкратце

<!-- BEGIN GENERATED: front page registry snapshot (render_status.py). Do not edit by hand. -->

**1190 зарегистрированных утверждений; последний TRACE: BGS-TRACE-1126.**
Доказано в заявленном объёме: 1098; на проверке: 24; условных: 25; открытых: 42; опровергнутых: 1.

Центральные задачи: BGS-BGS-001 — **open**; BGS-TRACE-005 — **open**.

### Последние зарегистрированные TRACE

Ниже — точные названия из англоязычного реестра, а не утверждение о доказанности всей программы. Ссылка ведёт на канонический источник; ограничения приведены в реестре.

| ID | Результат | Статус |
|---|---|---|
| [BGS-TRACE-1126](mathematics/fixed-map/native_critical_soft_schur_kinetic_stability.md) | Native Schur kinetic stability through the logarithmic soft regime and hard angular averages | proved |
| [BGS-TRACE-1125](mathematics/fixed-map/native_schur_positive_stationary_mass.md) | Native microscopic compressed resolvent has a positive stationary real-part floor | proved |
| [BGS-TRACE-1124](mathematics/fixed-map/cue_fourier_hard_schur_reference.md) | Hard Schur correction distinguishes assignments of identical CUE eigenvalues and Fourier color weights | proved |
| [BGS-TRACE-1123](mathematics/fixed-map/native_signed_color_hit_schur_log_bound.md) | Hard signed color-hit resummation and stronger full soft attenuation by Schur logarithm | proved |
| [BGS-TRACE-1122](mathematics/fixed-map/native_signed_and_monitored_color_collision_diagrams.md) | Suppression of coherent color-marked diagrams and monitored canonical sums | proved |
| [BGS-TRACE-1121](mathematics/fixed-map/native_log_clock_maximal_comb_flatness.md) | Uniform maximal-isotropic block flatness through logarithmic clocks | proved |
| [BGS-TRACE-1120](mathematics/fixed-map/native_growing_rank_comb_flatness_four_ninths.md) | Native one-step color block flatness at the four-ninths depth threshold | proved |
| [BGS-TRACE-1119](mathematics/fixed-map/native_same_color_poisson_square_suppression.md) | Absolute same-color microscopic Poisson square suppression by positive logarithmic clock averages | proved |
| [BGS-TRACE-1118](mathematics/fixed-map/native_maximal_comb_flatness_individual_entropy.md) | Maximal-isotropic native color block flatness and all-state entropy | proved |
| [BGS-TRACE-1117](mathematics/fixed-map/native_cross_hopping_log_joint_spectral_and_marked_frame.md) | Cross-hopping logarithmic joint spectral matrix-element laws and two-clock marked frames | proved |
| [BGS-TRACE-1116](mathematics/fixed-map/native_relative_leaf_contact_growing_conductor.md) | Relative analytic leaf-contact mixing at polynomial resolution for an open kicked-cat class | proved |
| [BGS-TRACE-1115](mathematics/fixed-map/native_two_site_full_cyclicity_no_pure_color.md) | Exact full coordinate cyclicity at two adjacent native sites for arbitrary integer clocks | proved |
| [BGS-TRACE-1114](mathematics/fixed-map/native_log_clock_torsion_color_analytic_leaf_contact.md) | Logarithmic-clock native Weyl-color mixing from analytic leaf contact | proved |
| [BGS-TRACE-1113](mathematics/fixed-map/open_kicked_cat_shifted_energy_transfer.md) | Shifted energy-transfer and eigenbasis spreading throughout an open kicked-cat class | proved |
| [BGS-TRACE-1112](mathematics/fixed-map/native_energy_transfer_shifted_windows_and_phase_plate_volume.md) | Native energy transfer in arbitrary long windows and local phase-plate volume contraction | proved |
| [BGS-TRACE-1111](mathematics/fixed-map/open_analytic_cat_observation_entropy_weyl_class.md) | Open analytic kicked-cat class with observation, coercivity and kinetic-row theorems | proved |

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

[Научная рукопись](manuscript/BGS_unified.pdf) — развиваемое полное изложение накопленной математики. [Самостоятельная монография](manuscript/monograph/BGS_standalone_edition.pdf) — отдельная читательская редакция. Ни одна не представляется завершённым доказательством BGS. Метаданные цитирования — в [CITATION.cff](CITATION.cff), архивные версии — по [концептуальному DOI Zenodo](https://doi.org/10.5281/zenodo.23919483). По возможности цитируйте конкретный результат и версию.

[Исправления](ERRATA.md) · [Источники истины](SOURCE_OF_TRUTH.md) · [Участие](CONTRIBUTING.md) · [Рецензирование](REVIEWING.md) · [Лицензии](LICENSE_POLICY.md)

Код распространяется под MIT, научные тексты, рукопись и данные — под CC BY 4.0 в соответствии с [политикой лицензирования](LICENSE_POLICY.md). ИИ применялся как инструмент исследования, работы с репозиторием, редактирования и проверки; статус в реестре не гарантирует внешнего признания, научного приоритета или новизны.
