---
title: Что уже сделано
description: Всё, что получила Anastacio Engine с момента форка Range Engine 1.6, месяц за месяцем.
sidebar:
  label: Что уже сделано
---

<div class="ae-h-hero">
<span class="ae-h-eyebrow">Журнал разработки · авг → ноя 2026</span>
<p class="ae-h-lead">Каждая строка ниже взята из технического журнала движка. Вот краткая версия: что изменилось для тех, кто делает игры.</p>
<dl class="ae-h-odo">
<div><dt>записей в журнале</dt><dd>984</dd></div>
<div><dt>опубликованных версий</dt><dd>15</dd></div>
<div><dt>платформы</dt><dd>4</dd></div>
</dl>
</div>

<section class="ae-h-month">
<header><span class="ae-h-num">08</span><div><h2>Август</h2><p>Основа: быстрее и с новыми частицами</p></div></header>
<div class="ae-h-grid">
<article><h3>Производительность</h3><ul>
<li>Анимированные персонажи считаются на видеокарте (GPU Skinning).</li>
<li>Листва с вырезами рисуется быстрее: 28 → 21 мс на кадр в тесте.</li>
<li>Дальние деревья автоматически превращаются в импосторы (плоское изображение).</li>
</ul></article>
<article><h3>Эффекты</h3><ul>
<li>Система частиц на GPU: готовые огонь, дым, пыль и искры.</li>
<li>Первые экранные фильтры (оттенки серого, негатив, сепия).</li>
</ul></article>
<article><h3>Редактор</h3><ul>
<li>Выбор между значками Range и UPBGE.</li>
<li>Меню ImGui организованы как компоненты.</li>
</ul></article>
</div>
</section>

<section class="ae-h-month">
<header><span class="ae-h-num">09</span><div><h2>Сентябрь</h2><p>Движок выходит за пределы Windows</p></div></header>
<div class="ae-h-grid">
<article><h3>Веб и мобильные</h3><ul>
<li>Игра работает в браузере: свет, тени, фильтры, звук, сохранения и Python.</li>
<li>Проверка и «Открыть в браузере» прямо из редактора.</li>
<li>Экспорт на Android (APK и AAB) с экранным управлением и датчиками движения.</li>
</ul></article>
<article><h3>Linux</h3><ul>
<li>Нативные редактор и плеер, переносимый пакет для многих дистрибутивов.</li>
<li>Cycles на картах NVIDIA (CUDA) и AMD (OpenCL).</li>
</ul></article>
<article><h3>Игра</h3><ul>
<li>Встроенные катсцены с временной шкалой.</li>
<li>Разрушения и взрывы, фокус и тряска камеры, дождь и облака в World.</li>
<li>Зоны эха (Reverb Area), события анимации и навмеш, обходящий препятствия.</li>
<li>Старые скрипты BGE/UPBGE работают без изменения импортов.</li>
</ul></article>
<article><h3>Редактор</h3><ul>
<li>Плавающая панель в 3D View, коллекции в Outliner и Asset Browser.</li>
<li>Интерфейс на English, Português, Español и Русский.</li>
<li>Logic Bricks превращаются в Python одной кнопкой.</li>
</ul></article>
<article><h3>Внутри движка</h3><ul>
<li>Ядро игры реорганизовано в 11 этапов с измерителями производительности.</li>
<li>Необязательный фиксированный шаг физики: игра идёт одинаково при любом FPS.</li>
</ul></article>
</div>
<p class="ae-h-rel">Версии 0.3.0 – 0.4.6</p>
</section>

<section class="ae-h-month">
<header><span class="ae-h-num">10</span><div><h2>Октябрь</h2><p>Новая графика, логика без кода и мультиплеер</p></div></header>
<div class="ae-h-grid">
<article><h3>Графика</h3><ul>
<li>Узлы материалов Cycles работают в игре: стекло, волосы, объём, небо.</li>
<li>Отражения (пробы и плоское зеркало), цветная тень витража и каскадные тени.</li>
<li>Тень от солнца с каскадами (CSM) и мягкие тени с полутенью (PCSS).</li>
<li>Эффекты постобработки в игре: Directional Blur, Color Correction, Tonemap, Glare, Crop и другие.</li>
<li>Объёмные облака, объёмный туман и непрямое освещение (bake и SSGI).</li>
<li>Узловые шейдеры с ветром, волнами, шерстью и тун-контуром.</li>
</ul></article>
<article><h3>Загрузка</h3><ul>
<li>«Запечённый» файл (<code>.cooked</code>): физика, шейдеры и меши готовы при открытии.</li>
<li>Экран загрузки с реальным прогрессом и сжатые текстуры DDS.</li>
<li>Выбирайте, что грузится со сценой, а что — только по необходимости.</li>
</ul></article>
<article><h3>Производительность</h3><ul>
<li>Static Batch: с ним мы сравниваемся с ThunderPlayer в бенчмарке.</li>
<li>Около 100 мест с повторяющейся работой пересмотрено в движке.</li>
<li>Game Trace, Performance Report и Scene Doctor показывают, где игра тормозит.</li>
<li>Auto Static Batch, компактный счётчик FPS и более дешёвый Python API.</li>
</ul></article>
<article><h3>Логика без кода</h3><ul>
<li>Logic Bricks 2.0 и Logic Tree: логика на узлах, превращающаяся в нативные брики.</li>
<li>Smart Components с мастером и 2D-фильтры с полями в панели.</li>
<li>UI Tree: меню и HUD собираются в редакторе узлов.</li>
</ul></article>
<article><h3>Игра</h3><ul>
<li>Нативный мультиплеер (LAN, интернет и браузер) и дополнение Steam.</li>
<li>World Sound: музыка, окружение, дождь и гром.</li>
<li>VR на телефоне, рэгдолл, вмятины от ударов и аркадные машины.</li>
<li>Языки игры и запись экрана со звуком.</li>
<li><code>Range.types.TrackLine</code>: трасса для гоночного ИИ.</li>
</ul></article>
<article><h3>Текст и диалоги</h3><ul>
<li>Text Boxes в игре: перенос строк, страницы и эффект печатной машинки.</li>
<li>Диалоги без кода: узел Dialogue Box в UI Tree.</li>
</ul></article>
<article><h3>Время и стабильность</h3><ul>
<li>Единые часы с масштабом времени; катсцена ставится на паузу вместе со сценой.</li>
<li>Общая проверка сцены, объектов, джойстика, LibLoad и мультиплеера; исправлено несколько вылетов.</li>
<li>Экспорт: Compile Scripts работает, а открытый <code>.range</code> больше не попадает в пакет.</li>
<li>Fixed Timestep с интерполяцией отрисовки, включён по умолчанию в новых сценах (0.6.1).</li>
</ul></article>
</div>
<p class="ae-h-rel">Версии 0.5.0 – 0.6.1</p>
</section>

<section class="ae-h-month">
<header><span class="ae-h-num">11</span><div><h2>Ноябрь</h2><p>Движок обретает голос</p></div></header>
<div class="ae-h-grid">
<article><h3>Микрофон</h3><ul>
<li>Кнопка Record в редакторе и запись в катсценах, Logic Tree и Sequencer.</li>
<li>Микрофон в игре: сенсор, актуатор Voice, ноды и <code>Range.audio</code> с голосовыми эффектами.</li>
<li>Работает также в Web и на Android.</li>
</ul></article>
<article><h3>Создание</h3><ul>
<li>Rec Play: запись Takes прямо во время игры, со слоями и перезаписью.</li>
<li>Автоматический персонаж из Fuse, без Mixamo.</li>
<li>Позы Character: присесть, ползти и поджаться в прыжке.</li>
<li>Track Tool: генератор трасс с полосами, наклоном и окружением.</li>
<li>Minimap в UI Tree.</li>
</ul></article>
<article><h3>Графика</h3><ul>
<li>Light Probe Volumes: непрямой свет от сетки зондов.</li>
<li>Текстуры KTX2 и DDS BC5 для карт нормалей.</li>
<li>FSR 1 — апскейл динамического разрешения по умолчанию.</li>
<li>Поверхности намокают во время дождя.</li>
</ul></article>
<article><h3>Производительность</h3><ul>
<li>Automatic Occluders: сам выбирает окклюдеры и включает окклюзию, только когда она полезна.</li>
<li>Trace Doctor объясняет, как исправить найденную проблему.</li>
</ul></article>
<article><h3>Стабильность</h3><ul>
<li>Вылеты, найденные автоматической проверкой операторов.</li>
<li>Капсула Character следует за мешем.</li>
<li>Экспорт включает модули, файлы проекта и <code>.cooked</code> с ассетами.</li>
</ul></article>
<article><h3>Обучение</h3><ul>
<li>38 интерактивных уроков внутри движка, с окном уроков.</li>
<li>Кнопка Help: значок «i» на каждой панели объясняет её назначение.</li>
<li>Mind Map: интеллект-карты в редакторе.</li>
</ul></article>
<article><h3>Дальше</h3><ul>
<li>GLSL-ноды из файлов и TAAU (временной апскейл).</li>
<li>Bake Probes для всех объёмов сразу.</li>
<li>Export to Desktop: экспорт на ПК в одном окне, без RangeArmor.</li>
<li>Box Impostor: дальние объекты становятся карточкой с объёмом.</li>
<li>Text Editor перечитывает скрипты, сохранённые в VS Code, и открывает файл в нём.</li>
</ul></article>
</div>
<p class="ae-h-rel">0.7.0 – 0.7.2 · Export to Desktop и Box Impostor вышли в 0.7.3</p>
</section>

<section class="ae-h-month">
<header><span class="ae-h-num">12</span><div><h2>Декабрь</h2><p>Большие сцены, цвет и физика</p></div></header>
<div class="ae-h-grid">
<article><h3>Производительность</h3><ul>
<li>Меньше нагрузки на процессор на объект в больших сценах.</li>
<li>Опциональный Depth Pre-Pass.</li>
<li>Draw Call Debugger: находит тяжёлый объект.</li>
<li>Закрытие сцен с тысячами объектов больше не зависает.</li>
</ul></article>
<article><h3>Графика</h3><ul>
<li>Панель Color Grading.</li>
<li>Переходы между сценами: 12 эффектов и свой шейдер.</li>
<li>Статичная трава одной кнопкой.</li>
<li>Простой профиль материала для слабых ПК.</li>
<li>Interior Mapping и Texture Array в узлах GLSL.</li>
<li>Ретрорефлексия для знаков, наклеек и светоотражающей ткани.</li>
<li>Туман с цветом вживую и Auto Color (следует за горизонтом).</li>
</ul></article>
<article><h3>Физика</h3><ul>
<li>Силовые поля в игре: ветер, вихрь и турбулентность.</li>
<li>Закреплённая ткань и панель шарниров.</li>
<li>Непрерывные столкновения (CCD) в панели.</li>
</ul></article>
<article><h3>Игра и редактор</h3><ul>
<li>Экран загрузки “Please Wait”.</li>
<li>Вибрация телефона в Web и APK.</li>
<li>Смена скрипта компонента без его удаления.</li>
<li>Папка настроек отдельно от Range.</li>
</ul></article>
</div>
<p class="ae-h-rel">Выпущено в версии 0.7.3 (11.12)</p>
</section>

<section class="ae-h-month">
<header><span class="ae-h-num">▶</span><div><h2>Видео</h2><p>Видеоредактор</p></div></header>
<div class="ae-h-grid">
<article><h3>Видео</h3><ul>
<li>Отдельный видеоредактор (Video Properties): медиа, простая шкала времени и плавающие кнопки.</li>
<li>Переходы, анимации, хромакей, VHS и текст со свечением, дымом и огнём.</li>
<li>Скорость видео и звуковые эффекты: эхо, рация, робот, басы и высокие.</li>
<li>ИИ может собрать и экспортировать видео через MCP.</li>
</ul></article>
</div>
<p class="ae-h-rel">Выйдет в следующей версии, после 0.7.4</p>
</section>

<p class="ae-h-foot">Нужны подробности? Полный журнал лежит в репозитории движка: <code>docs/changelog.md</code>. Что ещё впереди — в <code>docs/roadmap.md</code>.</p>
