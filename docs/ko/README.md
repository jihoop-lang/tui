# tui

키보드와 마우스로 조작하는 터미널 화면을 만들고 바뀐 셀만 다시 그리세요.

- [갤러리 실행](start.md)
- [예제 보기](#예제)

## 가이드

- [프레임 그리기](frame.md) ![](@/jihoop/computer.svg) 대체 화면을 열고 색을 입힌 인사말을 가운데 정렬합니다.
- [문자와 칸 너비](text.md) ![](@/jihoop/board.svg) 한글과 결합 문자, 이모지가 지정한 칸 안에 들어가도록 정렬합니다.
- [입력과 이벤트](events.md) ![](@/jihoop/typewriter.svg) 키 입력, 마우스 이벤트, 붙여넣기, 크기 변경과 작업 스레드 알림을 구분합니다.
- [Jihoox 콘솔](jihoox.md) ![](@/jihoop/board.svg) 글자 탐색기로 한글의 바이트와 표시 폭을 확인합니다.

## 예제

팔레트에서 색을 골라 보고 글자를 배치한 뒤 키 입력을 기다리는 코드를 살펴보세요.

### 색상 갤러리

![jterm에서 실행한 색상 팔레트](@/gallery.png)

Tab을 누르거나 색상 칸을 클릭하세요. q로 종료합니다. [시작하기 →](start.md)

### 레이블 줄이기

```jihoop
let ink = ui.style(0x8edacb, ui.DEFAULT, ui.BOLD)
let used = ui.label(f, 0, 0, 4, "한글판",
                    ui.ALIGN_LEFT, ink)
```

네 칸에 `한…`을 그리고 3을 반환합니다. [문자와 칸 너비 →](text.md)

### 입력 대기

```jihoop
var key = zeroed(ui.Key)
let status = ui.read_key(&term, -1, &key)
```

−1을 주면 제한 시간 없이 기다립니다. 키를 사용하기 전에 반환값을 확인하세요. [키 입력과 붙여넣기 →](events.md)

## 참고 자료

- [문제 해결](troubleshooting.md) 남는 칸을 처리하고 외부 출력 뒤에 화면을 복원합니다.
- [jterm](https://jihoop-lang.github.io/jterm/ko/) Wayland 터미널에서 갤러리를 실행합니다.
- [GitHub ↗](https://github.com/jihoop-lang/tui) tui 소스 코드와 예제, 테스트 계획을 살펴보세요.
