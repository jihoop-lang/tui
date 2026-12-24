# 이벤트 읽기와 터미널 복구

## 키 입력 기다리기

작업 스레드를 시작하기 전에 `ui.open`을 호출하세요. `ui.read_key(&term, timeout_ms, &key)`는 이벤트가 있으면 1, 시간이 지나면 0, 실패하면 음수를 반환합니다. 키에는 유니코드 스칼라 또는 특수 코드와 CTRL, ALT, SHIFT 비트가 들어 있습니다. 다음 입력을 읽기 전에 `key.text`를 복사하세요.

## 붙여넣기와 크기 변경

`PASTE_BEGIN`과 `PASTE_END` 사이의 바이트를 모은 뒤 UTF-8로 해석하세요. 한글 한 글자가 두 조각에 걸칠 수 있습니다. `RESIZE`가 오면 새 크기로 다음 프레임을 그리고 `CLOSE`에서 반복을 종료합니다.

## 알림과 종료

`ui.read_event(&term, timeout_ms, fd, &key)`로 작업 스레드의 알림도 기다립니다. `ui.WAKE`가 오면 쌓인 알림을 읽으세요. 파이프를 반복해서 읽으려면 먼저 `import libjihoop.platform as os`로 모듈을 가져와 `os.os_nonblocking(fd, true)`가 성공했는지 확인하세요. `os.os_read`의 반환값 `n`에 대해 `os.os_retryable_io(n)`이 참이면 다시 이벤트를 기다립니다. EOF나 그 밖의 오류가 발생하면 해당 파일을 감시에서 제외하세요.

모든 종료 경로에서 `ui.close`로 셸을 복원합니다. SIGKILL로 종료하면 복원할 수 없습니다.
