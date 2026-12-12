# -*- coding: utf-8 -*-
"""生成 static/i18n.js（简体为源文，繁体用 OpenCC，英文/俄文人工翻译）。"""

import json
import os
import re
from opencc import OpenCC

CC = OpenCC("s2twp")
OUT = r"C:\Users\kkk\dsh-work\bookcase-android\app\src\main\python\static\i18n.js"

# ---------------------------------------------------------------- 精确短语
# zh: (en, ru)
EXACT = {
    "书库": ("Bookcase", "Bookcase"),
    "书架": ("Shelf", "Полка"),
    "书单": ("Lists", "Списки"),
    "清理": ("Cleanup", "Очистка"),
    "设置": ("Settings", "Настройки"),
    "正在读取…": ("Loading…", "Загрузка…"),
    "读取中…": ("Loading…", "Загрузка…"),
    "搜索书名、作者…": ("Search title or author…", "Поиск по названию или автору…"),
    "全部": ("All", "Все"),
    "在读": ("Reading", "Читаю"),
    "未读": ("Unread", "Не начато"),
    "读完": ("Finished", "Прочитано"),
    "收藏": ("Favorites", "Избранное"),
    "全部格式": ("All formats", "Все форматы"),
    "全部标签": ("All tags", "Все теги"),
    "最近添加": ("Recently added", "Недавно добавленные"),
    "最近更新": ("Recently updated", "Недавно обновлённые"),
    "按书名": ("By title", "По названию"),
    "按作者": ("By author", "По автору"),
    "按大小": ("By size", "По размеру"),
    "＋ 新建": ("+ New", "+ Создать"),
    "＋ 添加书籍": ("+ Add books", "+ Добавить книги"),
    "分享书单": ("Share list", "Поделиться списком"),
    "迁移": ("Transfer", "Перенос"),
    "书架还是空的": ("Your shelf is empty", "Полка пока пуста"),
    "点右上角刷新按钮开始扫描": ("Tap refresh at the top right to scan",
                                 "Нажмите обновление справа сверху"),
    "会读取 Download 等目录里的 epub / pdf / mobi": (
        "Reads epub / pdf / mobi from Download and other folders",
        "Читает epub / pdf / mobi из Download и других папок"),
    "没有匹配的书": ("No matching books", "Нет подходящих книг"),
    "换个关键词，或清掉筛选条件试试": ("Try another keyword or clear the filters",
                                      "Попробуйте другое слово или сбросьте фильтры"),
    "这个书单还是空的": ("This list is empty", "Этот список пуст"),
    "点上面的「＋ 添加书籍」把书加进来": ("Tap “+ Add books” above", "Нажмите «+ Добавить книги»"),
    "阅读状态": ("Status", "Статус"),
    "标签": ("Tags", "Теги"),
    "简介": ("About", "Описание"),
    "开始阅读": ("Start reading", "Начать чтение"),
    "继续阅读": ("Continue reading", "Продолжить чтение"),
    "分享这本书": ("Share this book", "Поделиться книгой"),
    "在浏览器中打开原文件": ("Open original file", "Открыть исходный файл"),
    "移入回收站": ("Move to trash", "В корзину"),
    "还没有标签，比如「科幻」「待读」": ("No tags yet — e.g. “sci-fi”, “to read”",
                                      "Тегов нет — например, «фантастика»"),
    "还没有书单，建一个按阶段读": ("No lists yet — create one", "Списков нет — создайте"),
    "＋ 新建书单": ("+ New list", "+ Новый список"),
    "更换封面": ("Change cover", "Сменить обложку"),
    "恢复初始封面": ("Restore cover", "Вернуть обложку"),
    "未知作者": ("Unknown author", "Автор неизвестен"),
    "文件可能不完整，打不开就移入回收站": ("File may be incomplete; move it to trash if it won't open",
                                            "Файл может быть неполным — перенесите в корзину"),
    "字号": ("Font size", "Размер шрифта"),
    "白天": ("Day", "День"),
    "黑夜": ("Night", "Ночь"),
    "返回书架": ("Back to shelf", "К полке"),
    "返回": ("Back", "Назад"),
    "上一步": ("Back", "Назад"),
    "下一步": ("Next", "Далее"),
    "跳过": ("Skip", "Пропустить"),
    "开始使用": ("Get started", "Начать"),
    "点左右两侧屏幕翻页": ("Tap either side to turn pages", "Нажимайте по краям, чтобы листать"),
    "点左右两侧或横滑翻页": ("Tap the edges or swipe", "Нажимайте по краям или смахивайте"),
    "新建书单": ("New list", "Новый список"),
    "编辑书单": ("Edit list", "Изменить список"),
    "说明（可选）": ("Description (optional)", "Описание (необязательно)"),
    "名称": ("Name", "Название"),
    "保存": ("Save", "Сохранить"),
    "删除书单": ("Delete list", "Удалить список"),
    "取消": ("Cancel", "Отмена"),
    "确定": ("OK", "ОК"),
    "确认": ("Confirm", "Подтвердить"),
    "空书单": ("Empty list", "Пустой список"),
    "按阶段建书单，各自记录进度": ("Lists by stage, each with its own progress",
                                    "Списки по этапам со своим прогрессом"),
    "给书单起个名字": ("Name your list", "Назовите список"),
    "比如「2026 冬 · 社会学入门」": ("e.g. “Winter 2026 · Sociology 101”",
                                    "напр. «Зима 2026 · Социология»"),
    "扫描目录": ("Scan folders", "Папки сканирования"),
    "只读取这些目录里的电子书，不会移动或修改原文件。": (
        "Only these folders are indexed; files are never moved or modified.",
        "Индексируются только эти папки; файлы не изменяются."),
    "添加": ("Add", "Добавить"),
    "书库状态": ("Library status", "Состояние библиотеки"),
    "重新扫描": ("Rescan", "Сканировать заново"),
    "目录检查": ("Folder check", "Проверка папок"),
    "检查目录": ("Check folders", "Проверить папки"),
    "扫不到书时点这里：看书库能读到哪些目录，以及有没有漏掉的有书目录。": (
        "Books missing? See which folders are readable and which with books aren't indexed.",
        "Не хватает книг? Проверьте доступные папки и пропущенные."),
    "导入书单包": ("Import list pack", "Импорт набора"),
    "查找书单包": ("Find list packs", "Найти наборы"),
    "收到别人分享的书单 zip 后，先保存到 Download（微信里的文件要点「用其他应用打开」再存），再点这里找它。": (
        "Save a shared zip to Download first (in WeChat use “Open with…”), then find it here.",
        "Сначала сохраните zip в Download, затем найдите его здесь."),
    "用户 ID 与阅读进度": ("User ID & progress", "ID и прогресс"),
    "换设备时把 ID 填成一样，带进度清单的书包才能继承进度；ID 不一致就按新书处理。": (
        "Use the same ID on both devices to inherit progress; different IDs are new books.",
        "Одинаковый ID переносит прогресс; разные ID — книги новые."),
    "生成新 ID": ("Generate ID", "Создать ID"),
    "复制": ("Copy", "Копировать"),
    "手动填写": ("Enter manually", "Ввести вручную"),
    "导出阅读进度": ("Export progress", "Экспорт прогресса"),
    "导入阅读进度": ("Import progress", "Импорт прогресса"),
    "外观": ("Appearance", "Оформление"),
    "切换书库界面的日/夜配色；阅读器里的日/夜仍单独控制。": (
        "Switch light/dark for the app; the reader keeps its own setting.",
        "Смена темы приложения; в читалке своя настройка."),
    "新手指引": ("Getting started", "Первые шаги"),
    "第一次打开会自动弹出；随时可以在这里再看一遍。": (
        "Shown on first launch; reopen it here anytime.",
        "Показывается при первом запуске; откройте снова здесь."),
    "查看新手指引": ("Open guide", "Открыть руководство"),
    "关于": ("About", "О программе"),
    "检查更新": ("Check for updates", "Проверить обновления"),
    "说明": ("Notes", "Справка"),
    "当前版本 …": ("Current version …", "Текущая версия …"),
    "手动填写用户 ID": ("Enter user ID", "Введите ID"),
    "阅读进度迁移": ("Progress transfer", "Перенос прогресса"),
    "书单迁移": ("List transfer", "Перенос списков"),
    "生成": ("Generate", "Создать"),
    "关闭": ("Close", "Закрыть"),
    "导出范围": ("Export scope", "Область экспорта"),
    "导出到文本框": ("Export to text box", "Экспорт в поле"),
    "导入": ("Import", "Импорт"),
    "导入中…": ("Importing…", "Импорт…"),
    "查找中…": ("Searching…", "Поиск…"),
    "检查中，最多几秒…": ("Checking, a few seconds…", "Проверка, несколько секунд…"),
    "当前环境不支持系统分享，已打开原文件": (
        "Sharing isn't available here; opened the original file",
        "Обмен недоступен; открыт исходный файл"),
    "当前环境不支持系统分享（只在 App 里有）": (
        "System sharing is only available in the app",
        "Обмен доступен только в приложении"),
    "书单是空的": ("The list is empty", "Список пуст"),
    "欢迎使用书库": ("Welcome to Bookcase", "Добро пожаловать"),
    "语言": ("Language", "Язык"),
    "已复制": ("Copied", "Скопировано"),
    "复制失败，请手动长按选择": ("Copy failed — long-press to select", "Не скопировано — выделите вручную"),
    "没有发现新书": ("No new books", "Новых книг нет"),
    "扫描完成": ("Scan finished", "Готово"),
    "封面已更新": ("Cover updated", "Обложка обновлена"),
    "书单封面已更新": ("List cover updated", "Обложка списка обновлена"),
    "书单已更新": ("List updated", "Список обновлён"),
    "书单已删除": ("List deleted", "Список удалён"),
    "读取失败": ("Failed to read", "Не удалось прочитать"),
    "删除失败": ("Delete failed", "Не удалось удалить"),
    "保存失败": ("Save failed", "Не удалось сохранить"),
    "图片读不出来": ("Can't read this image", "Не удалось прочитать изображение"),
    "恢复自动封面": ("Restore auto cover", "Вернуть авто-обложку"),
    "更换书单封面": ("Change list cover", "Сменить обложку списка"),
    "全部书单": ("All lists", "Все списки"),
    "书库只做索引：数据库和封面存在": ("Bookcase only indexes — data and covers live in",
                                        "Bookcase только индексирует — данные и обложки в"),
    "里，原书不动。": (", your books stay untouched.", ", книги не изменяются."),
    "回收站在": ("Trash:", "Корзина:"),
    "，删除只是移进去。": (", deleting only moves them there.", ", удаление лишь перемещает."),
    "EPUB / PDF 都能在书库内阅读，进度自动保存；PDF 没有封面和页数。": (
        "EPUB and PDF can be read in-app with saved progress; PDFs have no cover or page count.",
        "EPUB и PDF читаются в приложении; у PDF нет обложки и страниц."),
    "详情页里可把书移入回收站，只是搬家，能找回。": (
        "The detail page can move a book to trash — reversible.",
        "На странице книги можно перенести в корзину — это обратимо."),
    "浏览器菜单里「添加到主屏幕」，就能像 App 一样从桌面直接进。": (
        "Use “Add to Home screen” to launch it like an app.",
        "Добавьте на главный экран, чтобы запускать как приложение."),
}

EXACT.update({
    "本书": ("books", "книг"),
    "占用空间": ("Space used", "Занято"),
    "组": ("groups", "групп"),
    "这本书": ("this book", "эту книгу"),
    "恢复": ("Restore", "Восстановить"),
    "删除": ("Delete", "Удалить"),
    "重命名": ("Rename", "Переименовать"),
    "全选": ("Select all", "Выбрать все"),
    "取消选择": ("Clear", "Снять выбор"),
    "已选择": ("Selected", "Выбрано"),
    "打不开的文件": ("Files that won't open", "Неоткрывающиеся файлы"),
    "完全重复的书": ("Exact duplicates", "Полные дубликаты"),
    "同名但文件不同": ("Same title, different files", "Одно название, разные файлы"),
    "文件名可整理": ("Filenames to tidy", "Имена файлов"),
    "杂项文件": ("Misc files", "Прочие файлы"),
    "其实是一本书": ("It's the same book", "Это одна книга"),
    "移除": ("Remove", "Убрать"),
    "打开": ("Open", "Открыть"),
    "打开文件夹": ("Open folder", "Открыть папку"),
    "已读": ("Read", "Прочитано"),
    "进度": ("Progress", "Прогресс"),
    "封面": ("Cover", "Обложка"),
    "添加标签": ("Add tag", "Добавить тег"),
    "删除标签": ("Remove tag", "Удалить тег"),
    "输入标签后回车": ("Type a tag, press Enter", "Введите тег и Enter"),
    "简介为空": ("No description", "Без описания"),
    "开始扫描…": ("Starting scan…", "Начинаю сканирование…"),
    "正在检查新书…": ("Checking for new books…", "Проверка новых книг…"),
    "已添加，点重新扫描开始索引": ("Added — tap Rescan to index", "Добавлено — нажмите «Сканировать»"),
    "已移入回收站": ("Moved to trash", "Перенесено в корзину"),
    "已恢复": ("Restored", "Восстановлено"),
    "已删除": ("Deleted", "Удалено"),
    "已保存": ("Saved", "Сохранено"),
    "已生成": ("Generated", "Создано"),
    "未知": ("Unknown", "Неизвестно"),
    "文件名": ("Filename", "Имя файла"),
    "大小": ("Size", "Размер"),
    "入库时间": ("Added", "Добавлено"),
    "没有可清理的": ("Nothing to clean", "Нечего чистить"),
    "完成": ("Done", "Готово"),
    "新建": ("New", "Создать"),
    "这本书的进度": ("This book's progress", "Прогресс книги"),
    "阅读进度": ("Reading progress", "Прогресс чтения"),
    "已读到这里": ("Read up to here", "Прочитано до этого места"),
    "跳到这一页": ("Jump to this page", "Перейти на страницу"),
})

EXACT.update({
    "搜书名、作者…": ("Search title or author…", "Поиск по названию или автору…"),
    "搜索书名、作者…": ("Search title or author…", "Поиск по названию или автору…"),
    "/sdcard/其他目录": ("/sdcard/other folder", "/sdcard/другая папка"),
    "如：2026 冬 · 社会学入门": ("e.g. Winter 2026 · Sociology 101", "напр. Зима 2026 · Социология"),
    "这一阶段想解决什么问题、阅读顺序、笔记…": (
        "What this stage is for, reading order, notes…",
        "Цель этапа, порядок чтения, заметки…"),
    "在这里粘贴进度 JSON…": ("Paste progress JSON here…", "Вставьте JSON прогресса…"),
    "在这里粘贴书单 JSON…": ("Paste lists JSON here…", "Вставьте JSON списков…"),
    "删除这本书？": ("Delete this book?", "Удалить эту книгу?"),
    "恢复这本书的初始封面？当前自定义封面会被替换。": (
        "Restore the original cover? Your custom cover will be replaced.",
        "Вернуть исходную обложку? Своя обложка будет заменена."),
    "生成新的用户 ID？之前用旧 ID 导出的进度包将无法继承。": (
        "Generate a new user ID? Packs exported with the old ID won't transfer progress.",
        "Создать новый ID? Прогресс старых наборов не перенесётся."),
    "按建议重命名这个文件？内容不会变。": (
        "Rename this file as suggested? Content won't change.",
        "Переименовать файл? Содержимое не изменится."),
    "恢复书单的自动封面？": ("Restore the list's auto cover?", "Вернуть авто-обложку списка?"),
})
# ---------------------------------------------------------------- 带变量的句子
# (正则, 英文替换, 俄文替换, 繁体替换-简体写法交给 OpenCC)
RULES = [
    (r"^共 (\d+) 本$", "Total: {1} books", "Всего книг: {1}", "共 {1} 本"),
    (r"^共 (\d+) 本 · (.+)$", "{1} books · {2}", "{1} книг · {2}", "共 {1} 本 · {2}"),
    (r"^在读 (\d+)$", "Reading: {1}", "Читаю: {1}", "在读 {1}"),
    (r"^(\d+) 个损坏$", "Broken: {1}", "Повреждено: {1}", "{1} 个损坏"),
    (r"^(\d+) 本$", "{1} books", "{1} книг", "{1} 本"),
    (r"^(\d+) 本 · 平均 (\d+)%$", "{1} books · avg {2}%", "{1} книг · в среднем {2}%", "{1} 本 · 平均 {2}%"),
    (r"^· 读完 (\d+)$", "· finished {1}", "· прочитано {1}", "· 读完 {1}"),
    (r"^共 (\d+) 本 · 在读 (\d+)$", "{1} books · {2} reading", "{1} книг · читаю {2}", "共 {1} 本 · 在读 {2}"),
    (r"^(\d+) 页$", "{1} pages", "{1} стр.", "{1} 页"),
    (r"^已读 (\d+)%$", "{1}% read", "Прочитано {1}%", "已读 {1}%"),
    (r"^(\d+) 个文件$", "{1} files", "{1} файлов", "{1} 个文件"),
    (r"^发现 (\d+) 本新书$", "{1} new books", "Новых книг: {1}", "发现 {1} 本新书"),
    (r"^进度匹配 (\d+) 本$", "Progress matched: {1}", "Сопоставлено: {1}", "进度匹配 {1} 本"),
    (r"^(\d+) 本没匹配到$", "{1} not matched", "Не сопоставлено: {1}", "{1} 本没匹配到"),
    (r"^(\d+) 组$", "{1} groups", "{1} групп", "{1} 组"),
    (r"^书单：(.+)$", "List: {1}", "Список: {1}", "书单：{1}"),
    (r"^保存失败：(.+)$", "Save failed: {1}", "Ошибка сохранения: {1}", "保存失败：{1}"),
    (r"^删除失败：(.+)$", "Delete failed: {1}", "Ошибка удаления: {1}", "删除失败：{1}"),
    (r"^生成失败：(.+)$", "Failed: {1}", "Ошибка: {1}", "生成失败：{1}"),
    (r"^导出失败：(.+)$", "Export failed: {1}", "Ошибка экспорта: {1}", "导出失败：{1}"),
    (r"^导入失败：(.+)$", "Import failed: {1}", "Ошибка импорта: {1}", "导入失败：{1}"),
    (r"^检查失败：(.+)$", "Check failed: {1}", "Ошибка проверки: {1}", "检查失败：{1}"),
    (r"^这本打不开：(.+)$", "Can't open: {1}", "Не открыть: {1}", "这本打不开：{1}"),
    (r"^打开失败：(.+)$", "Open failed: {1}", "Не удалось открыть: {1}", "打开失败：{1}"),
    (r"^恢复失败：(.+)$", "Restore failed: {1}", "Ошибка восстановления: {1}", "恢复失败：{1}"),
    (r"^读取书单失败：(.+)$", "Failed to load lists: {1}", "Ошибка загрузки списков: {1}", "读取书单失败：{1}"),
    (r"^当前版本 v(.+)$", "Current version v{1}", "Текущая версия v{1}", "当前版本 v{1}"),
    (r"^已是最新（v(.+?)，(.+)）$", "Up to date (v{1}, {2})", "Обновлений нет (v{1}, {2})", "已是最新（v{1}，{2}）"),
    (r"^已是最新（v(.+?)）$", "Up to date (v{1})", "Обновлений нет (v{1})", "已是最新（v{1}）"),
    (r"^发现新版本 v(.+)$", "New version v{1}", "Доступна версия v{1}", "发现新版本 v{1}"),
    (r"^你用的是开发版 v(.+?)，比线上发布版 v(.+?) 新。$",
     "You're on dev build v{1}, newer than release v{2}.",
     "У вас dev-сборка v{1}, новее релиза v{2}.",
     "你用的是开发版 v{1}，比线上发布版 v{2} 新。"),
    (r"^上次扫描：新增 (\d+)，更新 (\d+)，移除 (\d+)，共 (\d+) 个文件，用时 (.+)s$",
     "Last scan: +{1}, ~{2}, -{3}, {4} files in {5}s",
     "Прошлое сканирование: +{1}, ~{2}, -{3}, файлов {4}, {5} с",
     "上次扫描：新增 {1}，更新 {2}，移除 {3}，共 {4} 个文件，用时 {5}s"),
    (r"^扫描中 (\d+)/(\d+) · (.+)$", "Scanning {1}/{2} · {3}", "Сканирование {1}/{2} · {3}", "扫描中 {1}/{2} · {3}"),
    (r"^把《(.+?)》移入回收站？$", "Move “{1}” to trash?", "Переместить «{1}» в корзину?", "把《{1}》移入回收站？"),
    (r"^删除书单「(.+?)」？$", "Delete list “{1}”?", "Удалить список «{1}»?", "删除书单「{1}」？"),
]

# ---------------------------------------------------------------- 引导（富文本）
GUIDE = [
    ("欢迎使用书库",
     "书库只做一件事：把手机里的 epub / pdf 收成一个能搜、能分类、能记进度的书架。原书只读，不上传、不联网。",
     "Bookcase does one thing: turns the epub / pdf files on your phone into a shelf you can search, sort and track progress on. Files are read-only, never uploaded.",
     "Bookcase делает одно: превращает epub / pdf на телефоне в полку с поиском, сортировкой и прогрессом. Файлы только читаются, ничего не загружается.",
     "下面 6 步大约 1 分钟，看完就能上手；以后想重看，去 设置 → 新手指引。",
     "Six steps, about a minute. You can reopen it in Settings → Getting started.",
     "Шесть шагов, около минуты. Открыть снова: Настройки → Первые шаги."),
    ("先把书找出来",
     "第一次打开会请你授予「所有文件访问」，然后自动扫描 Download / Documents / Books。",
     "On first launch it asks for “All files access”, then scans Download / Documents / Books.",
     "При первом запуске нужно разрешение «Доступ ко всем файлам», затем сканируются Download / Documents / Books.",
     "少了几本？去 设置 →「目录检查」，能看到每个目录读到多少本，漏掉的目录可以一键添加。",
     "Missing books? Settings → “Folder check” shows how many books each folder yields; add missing folders in one tap.",
     "Не хватает книг? Настройки → «Проверка папок» покажет, сколько книг в каждой папке."),
    ("书架与查找",
     "顶部搜索书名 / 作者，下面按状态、格式、标签筛选，也能按书名、作者、大小排序。",
     "Search by title or author at the top; filter by status, format or tag; sort by title, author or size.",
     "Поиск по названию или автору сверху; фильтры по статусу, формату, тегу; сортировка.",
     "点一本书进详情：阅读状态、标签、书单、换封面都在那里。",
     "Tap a book for details: status, tags, lists and cover all live there.",
     "Нажмите на книгу: статус, теги, списки и обложка."),
    ("书单",
     "在「书单」页新建书单，把书批量加进去；每个书单有自己的说明和平均进度，适合按主题或阶段读。",
     "Create lists, add books in bulk; each list has its own description and average progress.",
     "Создавайте списки и добавляйте книги; у каждого свой прогресс.",
     "书单页的「迁移」可以导出 / 导入书单，换设备不会丢。",
     "“Transfer” on the Lists page exports/imports lists, so a new device keeps them.",
     "«Перенос» экспортирует и импортирует списки."),
    ("阅读",
     "EPUB：应用内阅读，点屏幕左右两侧翻页；底部点一下呼出进度条，可以拖着跳转。",
     "EPUB: read in-app, tap either side to turn pages; tap the bottom for the progress bar.",
     "EPUB: читайте в приложении, нажимайте по краям; внизу — полоса прогресса.",
     "PDF：内置阅读器，点左右或横滑翻页。PDF 没有封面和页数（Android 上装不了 PDF 解析库）。",
     "PDF: built-in reader, tap or swipe. PDFs have no cover or page count on Android.",
     "PDF: встроенная читалка. У PDF нет обложки и страниц на Android."),
    ("分享与换设备",
     "详情页「分享这本书」发原文件；书单页「分享书单」把整张书单打成一个 zip，里面带书目清单和阅读进度。",
     "“Share this book” sends the file; “Share list” packs the whole list into a zip with a manifest and progress.",
     "«Поделиться книгой» отправляет файл; «Поделиться списком» пакует список в zip с манифестом и прогрессом.",
     "对方在 设置 →「导入书单包」里导入；只有两边的用户 ID 一致，才会套用阅读进度。",
     "They import it via Settings → “Import list pack”; progress applies only if both sides use the same user ID.",
     "Импорт: Настройки → «Импорт набора»; прогресс применяется только при одинаковом ID."),
]


def js_dump(obj):
    return json.dumps(obj, ensure_ascii=False, indent=1)


def main():
    exact = {
        "zh-CN": {zh: zh for zh in EXACT},
        "zh-TW": {zh: CC.convert(zh) for zh in EXACT},
        "en": {zh: en for zh, (en, _) in EXACT.items()},
        "ru": {zh: ru for zh, (_, ru) in EXACT.items()},
    }
    rules = {"en": [], "ru": [], "zh-TW": []}
    for pat, en, ru, tw in RULES:
        rules["en"].append([pat, re.sub(r"\{(\d+)\}", r"$\1", en)])
        rules["ru"].append([pat, re.sub(r"\{(\d+)\}", r"$\1", ru)])
        rules["zh-TW"].append([pat, re.sub(r"\{(\d+)\}", r"$\1", CC.convert(tw))])
    guide = {"zh-CN": [], "zh-TW": [], "en": [], "ru": []}
    for title, body, en_body, ru_body, note, en_note, ru_note in GUIDE:
        guide["zh-CN"].append({"t": title, "b": body, "n": note})
        guide["zh-TW"].append({"t": CC.convert(title), "b": CC.convert(body), "n": CC.convert(note)})
        guide["en"].append({"t": title, "b": en_body, "n": en_note})  # 标题在 EXACT 里
        guide["ru"].append({"t": title, "b": ru_body, "n": ru_note})

    with open(os.path.join(os.path.dirname(__file__), "i18n_tail.js"), encoding="utf-8") as f:
        tail = f.read()

    js = (
        "/* 生成文件：简体为源文，繁体由 OpenCC 转换，英文/俄文人工翻译。 */\n"
        "window.BC_I18N = (function () {\n"
        "  var EXACT = " + js_dump(exact) + ";\n"
        "  var RULES = " + js_dump(rules) + ";\n"
        "  var GUIDE = " + js_dump(guide) + ";\n"
        + tail
        + "\n})();\n"
    )
    with open(OUT, "w", encoding="utf-8", newline="\n") as f:
        f.write(js)
    print("wrote", OUT, os.path.getsize(OUT), "bytes | exact", len(EXACT), "| rules", len(RULES), "| guide", len(GUIDE))


if __name__ == "__main__":
    main()
