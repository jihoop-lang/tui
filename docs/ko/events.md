# 이벤트 읽기와 터미널 복구

## 키 입력 기다리기

작업 스레드를 시작하기 전에 `ui.open`을 호출하세요. `ui.read_key(&term, timeout_ms, &key)`는 이벤트가 있으면 1, 시간이 지나면 0, 실패하면 음수를 반환합니다. 키에는 유니코드 스칼라 또는 특수 코드와 CTRL, ALT, SHIFT 비트가 들어 있습니다. 다음 입력을 읽기 전에 `key.text`를 복사하세요.

문자를 입력할 때는 먼저 `key.mods`로 단축키를 확인하세요. 터미널은 문자를
UTF-8로 보내거나 기본 CSI-u 형식이나 xterm의 `modifyOtherKeys` 형식으로
보낼 수 있습니다. 예를 들어 `한`, `ESC [ 54620 u`, `ESC [ 27 ; 1 ; 54620 ~`은
모두 `key.code == 54620`이고 `key.text`에 UTF-8 세 바이트가 들어 있습니다.
예시의 공백은 각 부분을 구분하기 위해 넣었습니다. Enter 같은 특수 키에는
문자 데이터가 없습니다.

`ui.decode`를 직접 호출한다면 입력 스트림마다 별도의 `ui.Decoder`를
사용하세요. 0을 반환하면 이벤트가 아직 완성되지 않은 상태입니다. 지금까지
받은 바이트를 보관하고 다음 입력을 덧붙여 다시 호출하세요. `key.text`는
입력 버퍼 또는 디코더의 메모리를 가리킵니다. 어느 쪽이든 재사용하기 전에
`key.bytes`만큼 복사하세요.
키 시퀀스 도중에 제어 바이트, 새 Escape 또는 UTF-8 문자가 들어오면
`ui.decode`는 끊긴 앞부분만 `ui.UNKNOWN`으로 처리합니다. 남은 바이트로
다시 호출하면 다음 키를 읽을 수 있습니다.

## 붙여넣기와 크기 변경

`PASTE_BEGIN`과 `PASTE_END` 사이의 바이트를 모은 뒤 UTF-8로 해석하세요. 한글 한 글자가 두 조각에 걸칠 수 있습니다. `RESIZE`가 오면 새 크기로 다음 프레임을 그리고 `CLOSE`에서 반복을 종료합니다.

## 마우스 입력

`ui.open` 다음에 `ui.set_mouse(&term, true)`를 호출하면 버튼, 드래그,
휠 이벤트를 요청합니다. 처음에는 마우스 추적이 꺼져 있습니다.
도중에 끄려면 `false`를 전달하세요. `ui.close`도 화면을 복원하기 전에
추적을 끕니다. 두 함수의 반환값으로 출력 오류를 확인하세요.

`key.code == ui.MOUSE`이면 `key.mouse.x`는 열, `key.mouse.y`는 행입니다.
`ui.Frame`처럼 둘 다 0부터 시작합니다. 보조 키는 `key.mods`로 확인하세요.
터미널 크기가 바뀌면 새로 배치한 화면을 기준으로 좌표를 확인하세요.

```jihoop
import tui as ui

fn clicked(key: *ui.Key, x: i64, y: i64) -> bool {
    if key.code != ui.MOUSE || key.mouse.x != x || key.mouse.y != y { return false }
    match key.mouse.action {
        ui.MousePress(button) => { return button == ui.LeftButton }
        _ => { return false }
    }
}
```

- `MousePress`, `MouseDrag`, `MouseRelease`에는 `LeftButton`, `MiddleButton`,
  `RightButton` 중 하나가 들어 있습니다. SGR 모드를 지원하지 않는 터미널은
  버튼을 놓을 때 `UnknownButton`을 보낼 수 있습니다.
- `MouseWheel(dx, dy)`는 한 칸의 움직임입니다. 왼쪽과 위쪽은 음수,
  오른쪽과 아래쪽은 양수입니다. 위로 굴리면 `(0, -1)`입니다.
- `MouseMove`는 버튼을 누르지 않고 움직인 경우입니다. 디코더는 모든 움직임을
  보고하는 스트림에서도 쓸 수 있습니다. `set_mouse`는 드래그만 요청합니다.

## 알림과 종료

`ui.read_event(&term, timeout_ms, fd, &key)`로 작업 스레드의 알림도 기다립니다. `ui.WAKE`가 오면 쌓인 알림을 읽으세요. 파이프를 반복해서 읽으려면 먼저 `import libjihoop.platform as os`로 모듈을 가져와 `os.os_nonblocking(fd, true)`가 성공했는지 확인하세요. `os.os_read`의 반환값 `n`에 대해 `os.os_retryable_io(n)`이 참이면 다시 이벤트를 기다립니다. EOF나 그 밖의 오류가 발생하면 해당 파일을 감시에서 제외하세요.

모든 종료 경로에서 `ui.close`로 셸을 복원합니다. SIGKILL로 종료하면 복원할 수 없습니다.
