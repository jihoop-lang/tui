# tui 0.4.0

[사용 설명서](https://jihoop-lang.github.io/tui/ko/) · [Jihoop 프로젝트](https://jihoop-lang.github.io/ko/) · [기여 안내](https://github.com/jihoop-lang/.github/blob/main/CONTRIBUTING.ko.md)

[English](README.md) · [갤러리 소스](examples/gallery.jhp)

jihoop으로 만든 터미널 UI 라이브러리입니다. 키 입력, 마우스 이벤트와 붙여넣기를
구분하고, 이전 화면과 비교해 바뀐 부분만 24비트 색상으로 그립니다.

## 실행하기

Git과 [Jihoop 0.30.0](https://jihoop-lang.github.io/jihoop/#install) 이상을 준비하세요.
카탈로그에서 갤러리를 확인하고 라이선스와 함께 설치하세요.

```sh
jihoop tool search tui
jihoop install tui
jihoop tool run tui -- --version
jihoop tool run tui
```

짧은 이름은 `main` 브랜치를 선택합니다. 주소와 브랜치를 직접 지정하려면
`jihoop install https://github.com/jihoop-lang/tui.git --branch main`을
사용하세요. `jihoop tool path tui`로 설치된 실행 파일의 경로를 확인할 수 있습니다.

리눅스 x86-64·AArch64, Apple Silicon macOS, Windows x64의 UTF-8 터미널에서
실행하세요. Windows에서는 Windows Terminal처럼 VT를 지원하는 콘솔에서
`out/tui.exe`를 실행합니다.

```sh
git clone https://github.com/jihoop-lang/tui.git
cd tui
jihoop build --offline
out/tui --version
out/tui
```

**←**와 **→** 또는 **Shift+Tab**과 **Tab**으로 색을 고르고 **q**로 종료합니다.
색상 칸을 클릭하거나 드래그하고 마우스 휠로도 색을 바꿀 수 있습니다.
터미널을 24 × 13까지 줄이면 긴 이름이 자동으로 줄어듭니다.

## Jihoox 글자 탐색기

[글자 탐색기](examples/jihoox.jhp)는 한글 음절과 자모, 결합 문자,
이모지를 UTF-8 바이트와 비트 단위로 보여 줍니다. 직접 입력한 줄도
살펴볼 수 있습니다. [Jihoox 콘솔 가이드](docs/ko/jihoox.md)에서
실제 화면과 직렬 터미널에 같은 프레임을 그리는 방법을 확인하세요.

```sh
jihoop test --offline console gallery hosts/jihoox
jihoop -C ../jihoox build sdk --offline
JIHOOP_LIB="$PWD/../jihoox/out/sdk/lib" jihoop build gallery --offline -O3
```

게스트 이미지에 `out/gallery`를 `/bin/gallery`로 넣고 `jihoox>` 프롬프트에서
`jihoox.launch("/bin/gallery", ["--ko"])`를 입력하세요. Tab으로 예문을 바꾸고
방향키로 글자를 고릅니다. Enter로 입력을 시작하고 Esc로 검사 화면에
돌아갑니다. Q로 닫습니다. `tui.jihoox`에는 콘솔과 시계 서비스만
필요합니다. 기존 `import tui`로 쓰는 글자 함수에는 SDK가 필요 없습니다.

## 라이브러리 검사하기

`jihoop test --list`로 [검사 목록](tests/main.jhp)을 살피고
`jihoop test --show unit/unicode`로 코드를 읽어 보세요.
`jihoop test unit/unicode`로 한 항목을, `jihoop test unit`으로 묶음을 실행합니다.
`jihoop ci desktop --offline`은 모든 데스크톱에서 두 최적화 수준을 검사합니다.
리눅스에서 `jihoop ci --offline`을 실행하면 가상 터미널과 파이프도 검사합니다.

리눅스용 [터미널 도구](testing/terminal.jhp)는 작업 문맥, 인자 목록, 작업 디렉터리를
받습니다. `term.open(ctx, words, dir, term.Terminal, 89, 29)`로 세션을 엽니다.
자식은 작업 문맥의 환경을 물려받습니다. 환경을 따로 구성하려면 문맥을 복사해
`clear_env`와 `set_env`를 사용하세요. `term.until(child.frames, "ready")`는
표시 다음의 바이트를 보관했다가 다음 호출에 사용합니다.
`term.send(ctx.mem, child.writer, "q")`로 키를 보내고 `term.finish(child)`로
종료 상태와 터미널 복구를 확인합니다. 세션을 중단할 때는 `term.close(child)`로
자식을 종료하고 파일 번호를 정리하세요.
시작 시간을 측정할 때는 터미널이나 파이프 설정을 마치고 자식을 실행하기
직전에 `std.time.monotonic_ns()` 값을 기록한 `child.started_ns`를 사용하세요.

일반 스트림은 `term.Pipes`, 표준 오류는 `term.Diagnostics`를 사용합니다.
`term.close_input(child)`로 입력을 끝내면 `term.wait_child(child, 4000)`이
원시 대기 상태를 반환합니다. [파이프](tests/pipes.jhp)와
[갤러리 세션](tests/terminal.jhp)에 예제가 있습니다.

## 내 프로그램에서 쓰기

프로젝트에서 `jihoop add tui`를 실행하면 `main` 브랜치의 라이브러리를
가져옵니다. `project.jhp`와 `jihoop.lock`을 함께 커밋하세요.

바로 옆 디렉터리에서 개발할 때는 `jihoop add tui path ../tui`를 사용하세요.
[작은 예제](README.md#draw-a-frame)는 한 줄을 가운데 정렬하고 키 입력을 기다립니다.

1. `import tui as ui`로 [패키지 진입점](mod.jhp)을 가져옵니다.
   기존 `import "@tui/tui.jhp" as ui`도 지원합니다. 작업 스레드를 시작하기 전에
   `ui.open`으로 터미널을 열고 모든 종료 경로에서 `ui.close`로 복원하세요.
   리눅스에서는 signalfd를 사용하고 macOS와 Windows에서는 입력을 기다리면서 화면
   크기를 확인합니다. 유닉스에서 `std.process`로 작업 프로세스를 시작할 때는
   `cmd.clear_signal_mask = true`로 설정하세요. 직접 fork했다면 자식에서 exec 전에
   `ui.restore_signals`를 호출하세요.
2. `ui.init`으로 화면을 준비합니다. 매 프레임마다 `ui.begin`이 반환한
   화면에 `fill`, `text`, `label`, `write`, `box`, `cursor`를 사용하고 `ui.present`로
   출력합니다. 좌표는 왼쪽 위가 (0, 0)이고 열, 행 순서입니다. 화면을 다 썼다면
   `ui.destroy`를 호출하세요.
3. `ui.read_key`는 이벤트가 있으면 1, 시간이 지나면 0, 오류 시 음수를
   반환합니다. 당장 읽을 수 없으면 남은 시간 동안 다시 기다립니다.
   `RESIZE`에서 새 크기로 다시 그리고 `CLOSE`에서 종료합니다.
   `key.text`는 다음 호출 전에 복사하세요. 붙여넣기는 `PASTE_BEGIN`과
   `PASTE_END` 사이의 바이트를 모두 모은 뒤 UTF-8로 해석하세요.
   작업 스레드의 알림도 함께 기다리려면
   `ui.read_event(&term, timeout_ms, fd, &key)`를 쓰세요.
   `key.code == ui.WAKE`이면 알림 디스크립터에서 읽고,
   EOF나 오류가 발생한 디스크립터는 다음 대기에서 제외하세요.
4. [마우스 입력](docs/ko/events.md#마우스-입력)은 기본적으로 꺼져 있습니다.
   `ui.open` 다음에 `ui.set_mouse(&term, true)`를 호출하면 클릭, 드래그,
   휠 이벤트를 받습니다. `key.code == ui.MOUSE`이면 `key.mouse.x`와
   `key.mouse.y`가 0부터 시작하는 열과 행입니다. `ui.close`가 추적을 끕니다.

## 바이트 위치에 커서 놓기

`ui.boundary_at_or_before(s, n, offset)`은 해당 글자의 시작 위치를,
`ui.boundary_at_or_after(s, n, offset)`은 끝 위치를 구합니다. 이미 글자
경계에 있으면 두 함수 모두 그 위치를 돌려줍니다. 예를 들어 `A한B`에서
바이트 위치 4는 한 음절을 이루는 두 자모 사이입니다. 두 함수는 각각 1과
10을 돌려줍니다. [글자 단위로 이동하기](docs/ko/text.md)에서 범위를
지정하거나 잘못된 바이트를 처리하는 방법을 확인하세요.

## 검사된 Jihoop 코드로 레이블 준비하기

[터미널 렌더러](src/unicode.jhp)는 [label.jihoop](label.jihoop)의 검사된
`printable` 함수를 가져옵니다. 같은 모듈의 `labelText`는 완성된 바이트 문자열을
받아 `Option(String)`을 반환합니다. 필요한 효과는 `Alloc`과 `State`입니다.
잘못된 바이트, C0·C1 제어 문자, DEL, 텍스트 방향을 바꾸거나 격리하는
제어 문자를 각각 `?`로 바꿉니다. 원래 입력에 있던 U+FFFD는 유지합니다.
바꾼 문자가 이미 읽은 범위에 들어가므로 쓰기 가능한 입력 복사본 하나로
처리합니다. 필터링 후 커서 이동과 잘라내기에는 기존 글자 함수를 사용하세요.

[예제](examples/label.jihoop)는 16MiB 이하의 일반 파일을 읽어 마지막에
줄바꿈을 덧붙이지 않고 결과를 출력합니다. 터미널 세션을 열지 않습니다.
붙여넣기 이벤트 중간에 UTF-8 문자가 끊길 수 있으므로 모든 조각을 합친 뒤
`labelText`에 넘기세요.

```sh
jihoop build checked_label --offline -O3
printf '안녕\tGori\n' > out/input.txt
out/checked-label out/input.txt
jihoop test --offline -O3 checked
```

예제는 `안녕?Gori?`를 출력합니다. 선택 테스트는 [네이티브 스칼라 함수](src/unicode.jhp)와
결과를 비교합니다. 선택된 스칼라가 출력 가능하고 다시 필터링해도 바뀌지
않는다는 두 명제의 증명은 다음 명령으로 검사합니다.

```sh
jihoop check --offline --cubical-proof out/label.jcube label.jihoop
jihoop check --offline --cubical-goals out/label.jgoals label.jihoop
jproof out/label.jcube out/label.jgoals
```

## 정해진 폭에 글자 맞추기

`ui.label(frame, x, y, width, text, alignment, style)`은 화면에 보이는 구간에
글자를 정렬합니다. `ui.ALIGN_LEFT`, `ui.ALIGN_CENTER`, `ui.ALIGN_RIGHT` 중
하나를 고르세요. 공간이 모자라면 온전한 글자까지만 그리고 `…`를 붙입니다.
예를 들어 네 칸에 `한글판`을 쓰면 `한…`을 그리고 실제 사용한 칸 수인 3을
반환합니다. 여백은 그대로 둡니다. 배경 전체를 칠하려면 먼저 `ui.fill`을 호출하세요.

한글과 한자는 두 칸을 차지합니다. 폭이 없는 결합 부호와 글자를 감싸는 부호는
앞 글자와 함께 처리하므로 `ก่`와 `שָׁ`는 각각 한 칸을 차지합니다.
`👩‍⚕️`처럼 여러 문자가 결합한 이모지와 `🇰🇷` 같은 국기는 각각 두 칸을 차지합니다.
너비가 모호한 문자는 한 칸으로 그립니다. 터미널마다 결과가 다를 수 있습니다.
탭과 줄바꿈 처리는 앱에서 담당합니다. 제어 문자와 잘못된 바이트는 물음표로
표시합니다. SIGKILL이나 비정상 종료 시 설정을 복원할 수 없습니다.

## 결합 부호 표 확인하기

라이브러리에 생성된 표가 들어 있습니다. 표를 확인하려면
[DerivedGeneralCategory.txt](https://www.unicode.org/Public/18.0.0/ucd/extracted/DerivedGeneralCategory.txt)와
[유니코드 라이선스](https://www.unicode.org/license.txt)를 내려받으세요.
저장소 최상위에서 `jihoop scripts/marks.jhp DerivedGeneralCategory.txt license.txt --check`를
실행합니다. `--check`를 빼면 `src/mark_data.jhp`를 다시 생성합니다.

[Apache-2.0 라이선스](LICENSE)를 따릅니다.
