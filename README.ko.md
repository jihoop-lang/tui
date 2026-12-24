# tui 0.2.0

[사용 설명서](https://jihoop-lang.github.io/tui/ko/) · [Jihoop 프로젝트](https://jihoop-lang.github.io/ko/) · [기여 안내](https://github.com/jihoop-lang/.github/blob/main/CONTRIBUTING.ko.md)

[English](README.md) · [갤러리 소스](examples/gallery.jhp)

jihoop으로 만든 터미널 UI 라이브러리입니다. 키 입력과 붙여넣기를
구분하고, 이전 화면과 비교해 바뀐 부분만 24비트 색상으로 그립니다.

## 실행하기

`jpm install tui`는 일치하는 GitHub 릴리스에서 갤러리를 받거나 jbuild로
빌드합니다. 현재 환경에 맞는 0.2.0 바이너리를 설치하려면
`jpm install tui --tag v0.2.0 --binary`를 실행하세요. `jpm path tui`로 소스도
찾아보려면 jbuild 0.2.0 이상에서 `jpm install tui --source`를 사용하세요.

리눅스 x86-64·AArch64, Apple Silicon macOS, Windows x64의 UTF-8 터미널에서
실행하세요. Windows에서는 Windows Terminal처럼 VT를 지원하는 콘솔에서
`out/tui.exe`를 실행합니다. `std.terminal.read_input`, `std.time`,
`libjihoop.platform.os_retryable_io`를 사용하므로 [Jihoop 0.16.0](https://github.com/jihoop-lang/jihoop)
이상과 같은 버전의 라이브러리가 필요합니다.

빌드와 테스트에는 [jbuild 0.2.0](https://github.com/jihoop-lang/jbuild) 이상을 사용하세요.

```sh
git clone https://github.com/jihoop-lang/tui.git
cd tui
jbuild build
out/tui --version
out/tui
```

**←**와 **→** 또는 **Shift+Tab**과 **Tab**으로 색을 고르고 **q**로 종료합니다.
터미널을 24 × 13까지 줄이면 긴 이름이 자동으로 줄어듭니다.
jbuild는 `JIHOOP`에 지정한 컴파일러의 절대 경로, `../jihoop/out/jihoop`,
`PATH`의 `jihoop` 순서로 찾습니다. 모든 네이티브 호스트에서 `jbuild test unit hosts`로 검사할 수 있습니다.
리눅스에서는 `jbuild test`가 [Jihoop Script](https://github.com/jihoop-lang/jihoop-script)와 가상 터미널을
이용해 `-O0`과 `-O3`에서 검사합니다.

[테스트 계획](build.jbuild)에 등록된 검사와 파일 위치는 `jbuild test --list`로 확인합니다.
`jbuild test --show unit/unicode`로 준비 과정과 기대 결과를 읽은 뒤
`jbuild test unit/unicode`로 한 항목을, `jbuild test unit`로 묶음을 실행하세요.

[터미널 테스트 도구](testing/terminal.jhps)는 레코드 반환과 `read_fd`, `write_fd`를
지원하는 Script를 사용합니다. 연결마다 `let take = frame_reader(fd)`를 한 번
실행한 뒤 `take(b"ready")`로 표시까지 읽으세요. 표시 뒤의 바이트는 다음
호출에 사용합니다. `pipe_ends()`는 읽기와 쓰기 순서로 파일 번호를 반환합니다.

`session(cols, rows, interact, argv=["./tool", "a b"])`는 명령을 실행하고
터미널 복구를 확인합니다. 실행 파일 경로와 인자 목록을 주고 필요하면 `env`와
`cwd`를 지정하세요. 기본값은 빈 환경에서 `./pty-program`을 실행하는 것입니다.
Script의 `CString`과 `Argv`를 통해 셸을 거치지 않고 `execve`에 인자를 넘깁니다.

세션을 직접 구성할 때는 `@std/testing.jhps`에서 `with_cleanup`을
가져오세요. 콜백 안에서 `terminal_pair(defer, cols, rows)`를 호출하면 마스터와
슬레이브, 슬레이브를 미리 닫는 함수를 받습니다.
`start_child(defer, argv, slave, slave, slave, controlling=true)`는
세션 리더를 시작하고 PID를 반환합니다. 파이프를 쓸 때는 `piped_child(defer, argv)`가
프로그램을 실행하고 PID와 읽기, 쓰기 파일 번호, EOF를 보내는 함수를 반환합니다.
`diagnostic=true`를 주면 표준 출력을 버리고 표준 오류를 읽습니다.
`wait_child(pid)`는 원시 대기 상태를 반환합니다. 콜백이 실패해도 자식 프로세스를
회수하고 열린 파일을 닫습니다.

## 내 프로그램에서 쓰기

프로젝트에서 아래 명령을 실행하고 생성된 잠금 파일을 커밋하세요.

```sh
jihoop add tui git https://github.com/jihoop-lang/tui.git tag v0.2.0
```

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

## 정해진 폭에 글자 맞추기

`ui.label(frame, x, y, width, text, alignment, style)`은 화면에 보이는 구간에
글자를 정렬합니다. `ui.ALIGN_LEFT`, `ui.ALIGN_CENTER`, `ui.ALIGN_RIGHT` 중
하나를 고르세요. 공간이 모자라면 온전한 글자까지만 그리고 `…`를 붙입니다.
예를 들어 네 칸에 `한글판`을 쓰면 `한…`을 그리고 실제 사용한 칸 수인 3을
반환합니다. 여백은 그대로 둡니다. 배경 전체를 칠하려면 먼저 `ui.fill`을 호출하세요.

한글, 한자, 결합 악센트와 일부 이모지 시퀀스의 너비를 처리합니다.
너비가 모호한 문자는 한 칸으로 그립니다. 터미널마다 결과가 다를 수 있습니다.
탭과 줄바꿈 처리는 앱에서 담당합니다. 제어 문자와 잘못된 바이트는 물음표로
표시합니다. SIGKILL이나 비정상 종료 시 설정을 복원할 수 없습니다.

[Apache-2.0 라이선스](LICENSE)를 따릅니다.
