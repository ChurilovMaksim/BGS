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

**1122 зарегистрированных утверждений; последний TRACE: BGS-TRACE-1058.**
Доказано в заявленном объёме: 1030; на проверке: 24; условных: 25; открытых: 42; опровергнутых: 1.

Центральные задачи: BGS-BGS-001 — **open**; BGS-TRACE-005 — **open**.

### Последние зарегистрированные TRACE

Ниже — точные названия из англоязычного реестра, а не утверждение о доказанности всей программы. Ссылка ведёт на канонический источник; ограничения приведены в реестре.

| ID | Результат | Статус |
|---|---|---|
| [BGS-TRACE-1058](mathematics/fixed-map/native_far_fixed_partial_backbone_robust_true_sector.md) | Fixed-mask matched backbone rank and robust forty-percent-free far sector | proved |
| [BGS-TRACE-1057](mathematics/fixed-map/native_far_partial_matching_coherent_free_arcs.md) | Short far partial matching with coherent free tuple arcs | proved |
| [BGS-TRACE-1056](mathematics/fixed-map/native_algebraic_pin_parametric_transversality.md) | Exact eigenphase-velocity transversality at the algebraic physical pin | proved |
| [BGS-TRACE-1055](mathematics/fixed-map/native_kinetic_curvature_two_hop_residue.md) | Actual Hamiltonian resolvent curvature and two-hop residue identities | proved |
| [BGS-TRACE-1054](mathematics/fixed-map/native_signed_short_dephasing_limit.md) | Sharp signed short-dephasing floor and connected Hamiltonian rectangle | proved |
| [BGS-TRACE-1053](mathematics/fixed-map/native_high_hook_poisson_tail_inequality.md) | Native high-hook transfer and the microscopic Poisson-square tail | proved |
| [BGS-TRACE-1052](mathematics/fixed-map/native_far_additive_offset_entropy_cancellation.md) | Low-entropy additive Weyl grade-offset cancellation in true far dictionaries | proved |
| [BGS-TRACE-1051](mathematics/fixed-map/native_far_full_resonance_absolute_entropy.md) | Full positive arithmetic resonance and sharp absolute far-pair entropy obstruction | proved |
| [BGS-TRACE-1050](mathematics/fixed-map/native_far_short_track_fourier_cancellation.md) | Short-track far cancellation and full partition-lattice permutation unions | proved |
| [BGS-TRACE-1049](mathematics/fixed-map/native_far_generic_permutation_arithmetic_rank.md) | Modular Green phase and generic far permutation rank | proved |
| [BGS-TRACE-1048](mathematics/fixed-map/native_uncharged_hall_littlewood_self_inversive.md) | Hall-Littlewood diagonal resummation and original-Haar grouped CUE reference | proved |
| [BGS-TRACE-1047](mathematics/fixed-map/native_far_equal_displacement_area_cancellation.md) | Exact relative-area cancellation in a genuinely far physical Weyl family | proved |
| [BGS-TRACE-1046](mathematics/fixed-map/native_fine_block_all_uncharged_spectral_functional.md) | Complete uncharged cycle spectral functional and conditional fixed-block limit | proved |
| [BGS-TRACE-1045](mathematics/fixed-map/native_hamiltonian_ellipticity_two_hop_frame.md) | Three-clock Hamiltonian ellipticity and positive two-hop occupancy frame | proved |
| [BGS-TRACE-1044](mathematics/fixed-map/native_hamiltonian_heisenberg_transport.md) | Native Hamiltonian row transport and exact microscopic kinetic criterion | proved |
| [BGS-TRACE-1043](mathematics/fixed-map/native_fixed_block_relative_deck_uniformity.md) | Fixed-block relative deck uniformity and rare-noise determinant stability | proved |

[Все статусы и границы](STATUS.md) · [полный реестр](record/claim_registry.md) · [хронология](record/claim_ledger.md).

<!-- END GENERATED: front page registry snapshot (render_status.py) -->

## Основные результаты программы

В таблице выделены опорные механизмы, а не набор утверждений, вместе доказывающих BGS. Последующие продвижения отражаются в автоматически обновляемом списке выше и [полном указателе теорем](mathematics/results.md).

| Направление | Что установлено в указанном объёме | Оставшаяся граница |
|---|---|---|
| Арифметика и спектр | [Четырёхтактовое разделение при $41^{33}$ (BGS-TRACE-834)](mathematics/fixed-map/physical_native_41_n33_full_four_clock_form_factor.md) | Явная конечная размерность, не бесконечная последовательность. |
| Знаковая интерференция | [Прямой вклад большинства совпадений (BGS-TRACE-983)](mathematics/fixed-map/native_position_direct_majority_union.md), [знаковое решето всех начал (BGS-TRACE-1018)](mathematics/fixed-map/native_all_start_position_mobius_sieve.md) | Полный дальний знаковый остаток не вычислен. |
| Геометрия Вейля | [Точные порядки моментов (BGS-TRACE-1027)](mathematics/fixed-map/native_vertical_caustic_weyl_moments.md), [вертикальная редукция вставки (BGS-TRACE-1033)](mathematics/fixed-map/native_full_vertical_reduction.md) | Длинная когерентная вертикальная корреляция открыта. |
| Детерминированные циклы | [Снятие зарядов в мелкоблочной группировке (BGS-TRACE-1037)](mathematics/fixed-map/native_fine_block_all_cycle_charge_removal.md) | Незаряженный остаток и отсутствие общих слов требуют оценки. |
| Границы вспомогательных методов | [Барьер порядкосохраняющего транспорта (BGS-TRACE-1040)](mathematics/fixed-map/order_preserving_heisenberg_transport_barrier.md) | Сравнительная ненативная модель, не контрпример для исходного отображения. |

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
