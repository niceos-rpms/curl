# curl

## English

### Overview
curl is an upstream project that provides both a command-line tool and the libcurl transfer library. The curl tool transfers data to or from servers using URL syntax. libcurl provides the underlying client-side transfer functionality used by applications that embed curl support. (<a href="https://curl.se/docs/manpage.html?data1=bt63713lb" target="_blank" rel="noopener noreferrer">curl.se</a>)

### Purpose and typical use cases
Typical use cases for curl include scripted data transfer, HTTP request testing, file downloads, form submission, API interaction, proxy-based transfer, and automation in build or deployment workflows. It is commonly used from shells, scripts, CI jobs, and maintenance tasks that need non-interactive network transfers. (<a href="https://curl.se/docs/tooldocs.html" target="_blank" rel="noopener noreferrer">curl.se</a>)

Typical users include:
- system administrators who automate downloads or service checks;
- developers who test HTTP APIs or reproduce network requests;
- CI/CD maintainers who fetch artifacts or submit build inputs;
- security engineers who inspect or reproduce transfer behavior;
- desktop users who need a command-line transfer tool. (<a href="https://curl.se/docs/tooldocs.html" target="_blank" rel="noopener noreferrer">curl.se</a>)

In a Linux distribution, curl is typically packaged as a user-facing transfer utility and as a dependency for software that links against libcurl. NiceOS maintainers should verify the exact packaging split used in this branch. (<a href="https://curl.se/docs/faq.html" target="_blank" rel="noopener noreferrer">curl.se</a>)

### Upstream project
The upstream project homepage is <a href="https://curl.se" target="_blank" rel="noopener noreferrer">https://curl.se</a>. Official documentation is published at <a href="https://curl.se/docs/" target="_blank" rel="noopener noreferrer">https://curl.se/docs/</a>, including the command-line man page, the tool documentation, the tutorial, and the libcurl documentation set. (<a href="https://curl.se/docs/" target="_blank" rel="noopener noreferrer">curl.se</a>)

### Dist-git repository contents
This dist-git repository is intended to contain packaging sources and metadata, not the full upstream release content.

Expected repository layout:
- `SPECS/` — RPM spec files and packaging logic;
- `SOURCES/` — source manifests and other non-code source metadata used by the RPM build;
- `METADATA/` — repository metadata used by the dist-git workflow;
- `SBOM/` — software bill of materials data when maintained for the package.

Large upstream source archives are intentionally not stored in this Git repository. Maintainers should keep only the packaging files and the source-tracking metadata required to reconstruct the build inputs. (<a href="https://curl.se/docs/" target="_blank" rel="noopener noreferrer">curl.se</a>)

### Source storage and integrity policy
NiceOS tracks upstream source integrity through manifest files stored in `SOURCES/`. The repository should not contain a verbatim copy of large upstream archives unless the packaging workflow explicitly requires it.

When updating the package, NiceOS maintainers should verify that:
- the source manifest references the intended upstream release material;
- the files listed in `SOURCES/` match the expected upstream inputs;
- the packaging metadata still corresponds to the selected upstream release;
- any regenerated source list or manifest file is updated consistently.

Do not record archive hashes or other mutable per-release digest values in this README. If a source manifest format changes upstream or in NiceOS tooling, maintainers should verify whether regeneration is required.

### NiceOS maintenance notes
Before updating `curl`, maintainers should check:
- upstream release notes and documentation changes that affect packaging or behavior;
- whether the spec file needs adjustments for renamed options, new subpackages, or changed build-time documentation handling;
- whether source manifests in `SOURCES/` need regeneration;
- whether `SBOM/` or other metadata files need refresh;
- whether build flags or bundled components have changed in a way that affects distribution policy.

Risks to consider:
- protocol or option behavior changes that affect scripts and automation;
- documentation or man-page generation changes;
- source manifest mismatches after an upstream version update;
- packaging differences between source-only updates and metadata-only updates.

If any of these points cannot be confirmed from the available package metadata, NiceOS maintainers should verify them before committing the update.

### Build and verification checklist
For RPM maintenance, a typical checklist is:
1. Confirm the upstream source to be packaged and the corresponding manifest entries in `SOURCES/`.
2. Review the spec file for changed build requirements, documentation handling, or subpackage layout.
3. Refresh any generated packaging metadata only when the build process requires it.
4. Build the package in a clean environment.
5. Inspect build logs for unexpected changes in configured features, bundled components, or documentation generation.
6. Run package-level verification appropriate for the branch policy, such as installability checks and basic command invocation tests.
7. Confirm that installed files, man pages, and library artifacts match the intended packaging split.
8. Review `SBOM/` and other repository metadata if the branch policy requires them.

### References
- <a href="https://curl.se" target="_blank" rel="noopener noreferrer">curl project homepage</a>
- <a href="https://curl.se/docs/" target="_blank" rel="noopener noreferrer">curl documentation overview</a>
- <a href="https://curl.se/docs/manpage.html" target="_blank" rel="noopener noreferrer">curl man page</a>
- <a href="https://curl.se/docs/tooldocs.html" target="_blank" rel="noopener noreferrer">curl tool documentation</a>
- <a href="https://curl.se/docs/faq.html" target="_blank" rel="noopener noreferrer">curl FAQ</a>
- <a href="https://curl.se/libcurl/" target="_blank" rel="noopener noreferrer">libcurl overview</a>

## Русский

### Обзор
curl — это upstream-проект, который поставляет командную утилиту и библиотеку передачи данных libcurl. Утилита curl передаёт данные к серверу или от сервера с использованием URL-синтаксиса. libcurl предоставляет базовую клиентскую функциональность передачи данных, которую используют приложения, интегрирующие поддержку curl. (<a href="https://curl.se/docs/manpage.html?data1=bt63713lb" target="_blank" rel="noopener noreferrer">curl.se</a>)

### Назначение и типовые сценарии использования
Типовые сценарии использования curl включают автоматизированную передачу данных в скриптах, проверку HTTP-запросов, загрузку файлов, отправку форм, работу с API, передачу через прокси и использование в сборках или сценариях развёртывания. Утилита часто применяется из shell, скриптов, CI-задач и регламентных операций, где требуется неинтерактивная работа с сетью. (<a href="https://curl.se/docs/tooldocs.html" target="_blank" rel="noopener noreferrer">curl.se</a>)

Типичные пользователи:
- системные администраторы, которые автоматизируют загрузки или проверки сервисов;
- разработчики, которые тестируют HTTP API или воспроизводят сетевые запросы;
- сопровождающие CI/CD, которые получают артефакты или передают входные данные сборки;
- специалисты по безопасности, которые анализируют или воспроизводят поведение передачи данных;
- пользователи рабочих станций, которым нужна командная утилита для передачи данных. (<a href="https://curl.se/docs/tooldocs.html" target="_blank" rel="noopener noreferrer">curl.se</a>)

В Linux-дистрибутиве curl обычно поставляется как пользовательская утилита передачи данных и как зависимость для программ, которые связываются с libcurl. Точную схему разбиения пакетов для этой ветки NiceOS maintainer'ы должны проверить по метаданным пакета. (<a href="https://curl.se/docs/faq.html" target="_blank" rel="noopener noreferrer">curl.se</a>)

### Upstream-проект
Домашняя страница upstream-проекта: <a href="https://curl.se" target="_blank" rel="noopener noreferrer">https://curl.se</a>. Официальная документация размещена на <a href="https://curl.se/docs/" target="_blank" rel="noopener noreferrer">https://curl.se/docs/</a>, включая man page утилиты, документацию по инструменту, руководство и набор документации libcurl. (<a href="https://curl.se/docs/" target="_blank" rel="noopener noreferrer">curl.se</a>)

### Содержимое dist-git репозитория
Этот dist-git репозиторий предназначен для файлов сопровождения и метаданных упаковки, а не для полного содержимого upstream-релиза.

Ожидаемая структура репозитория:
- `SPECS/` — spec-файлы RPM и логика упаковки;
- `SOURCES/` — манифесты исходных данных и другая метаинформация, используемая при сборке RPM;
- `METADATA/` — метаданные репозитория, используемые в dist-git workflow;
- `SBOM/` — данные software bill of materials, если они ведутся для пакета.

Большие архивы исходного кода upstream намеренно не хранятся в этом Git-репозитории. Сопровождающие должны хранить только файлы упаковки и метаданные отслеживания исходников, необходимые для воспроизведения входных данных сборки. (<a href="https://curl.se/docs/" target="_blank" rel="noopener noreferrer">curl.se</a>)

### Политика хранения исходных файлов и контроля целостности
NiceOS отслеживает целостность исходных данных upstream через файлы-манифесты, хранящиеся в `SOURCES/`. Репозиторий не должен содержать полную копию больших upstream-архивов, если это не требуется явно workflow упаковки.

При обновлении пакета сопровождающие NiceOS должны проверить:
- что манифест исходников ссылается на нужный upstream-релиз;
- что файлы в `SOURCES/` соответствуют ожидаемым входным данным upstream;
- что метаданные упаковки всё ещё соответствуют выбранному upstream-релизу;
- что все регенерируемые файлы манифеста или списка исходников обновлены согласованно.

Не следует включать в этот README архивные хэши или иные изменяемые значения digest для конкретного релиза. Если формат манифеста исходников изменился в upstream или в инструментах NiceOS, сопровождающим нужно проверить, требуется ли регенерация.

### Замечания по сопровождению в НАЙС.ОС
Перед обновлением `curl` сопровождающим следует проверить:
- заметки о выпуске upstream и изменения документации, влияющие на упаковку или поведение;
- требуется ли правка spec-файла из-за переименованных опций, новых подпакетов или изменений в сборке документации;
- требуется ли регенерация манифестов в `SOURCES/`;
- нужно ли обновить `SBOM/` или другие файлы метаданных;
- не изменились ли параметры сборки или состав включённых компонентов так, что это влияет на политику дистрибутива.

Риски, которые следует учитывать:
- изменения поведения протоколов или опций, влияющие на скрипты и автоматизацию;
- изменения в генерации документации или man pages;
- несоответствие source-manifest после обновления upstream-версии;
- различия между обновлением только исходников и обновлением только метаданных.

Если какой-либо из этих пунктов нельзя подтвердить по доступным метаданным пакета, сопровождающим NiceOS следует проверить его перед внесением обновления.

### Контрольный список сборки и проверки
Типовой контрольный список для сопровождения RPM:
1. Подтвердить выбранный upstream-исходник и соответствующие записи в манифесте `SOURCES/`.
2. Проверить spec-файл на предмет изменений в зависимостях сборки, обработке документации и структуре подпакетов.
3. Обновлять генерируемые метаданные упаковки только тогда, когда этого требует процесс сборки.
4. Собрать пакет в чистом окружении.
5. Проверить журналы сборки на неожиданные изменения в наборе включённых возможностей, bundled-компонентах или генерации документации.
6. Выполнить проверки уровня пакета, соответствующие политике ветки, например проверку устанавливаемости и базовый тест запуска утилиты.
7. Убедиться, что установленные файлы, man pages и библиотечные артефакты соответствуют целевому разбиению пакета.
8. Проверить `SBOM/` и другие метаданные репозитория, если это требуется политикой ветки.

### Ссылки
- <a href="https://curl.se" target="_blank" rel="noopener noreferrer">Домашняя страница проекта curl</a>
- <a href="https://curl.se/docs/" target="_blank" rel="noopener noreferrer">Обзор документации curl</a>
- <a href="https://curl.se/docs/manpage.html" target="_blank" rel="noopener noreferrer">man page curl</a>
- <a href="https://curl.se/docs/tooldocs.html" target="_blank" rel="noopener noreferrer">Документация по curl tool</a>
- <a href="https://curl.se/docs/faq.html" target="_blank" rel="noopener noreferrer">FAQ curl</a>
- <a href="https://curl.se/libcurl/" target="_blank" rel="noopener noreferrer">Обзор libcurl</a>

## Dist-git repository notes

- Package repository: `rpms/curl`
- NiceOS branch: `niceos-5.2`
- This README is intentionally stable and does not include EVR, source archive checksums or lock hashes.
