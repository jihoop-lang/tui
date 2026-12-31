# Jihoox 콘솔 사용하기

TUI 프레임 하나를 포그라운드 텍스트 화면과 COM1 직렬 터미널에 함께
표시할 수 있습니다. 화면 글꼴은 커널이 제공합니다. 콘솔과 시계 서비스만
있으면 되며 GUI 패키지, 그래픽 라이브러리, 외부 글꼴은 필요 없습니다.

## 글자 탐색기 실행하기

Jihoop 0.30.0과 SDK에 `jihoox.screen`이 포함된
[Jihoox](https://github.com/jihoop-lang/jihoox)를 준비하세요.
tui와 Jihoox를 같은 상위 디렉터리에 두고 tui에서 빌드합니다.

```sh
jihoop test --offline console gallery hosts/jihoox
jihoop -C ../jihoox build sdk --offline
JIHOOP_LIB="$PWD/../jihoox/out/sdk/lib" jihoop build gallery --offline -O3
```

Jihoox 이미지에 `out/gallery`를 `/bin/gallery`로 넣으세요.
`jihoox>` 프롬프트에서 `jihoox.launch("/bin/gallery", ["--ko"])`를 입력하면
한국어판이, `jihoox.run("/bin/gallery")`를 입력하면 영어판이 열립니다.
화면은 최소 44열 20행이어야 합니다. 기본 빌드 대상은
기존 데스크톱 팔레트 예제입니다.

1. 첫 예문인 한글에서 ‘한’을 고르세요. 유니코드 스칼라 값은 U+D55C입니다.
   UTF-8로는 `ED 95 9C` 세 바이트이며 화면에서 두 칸을 차지합니다.
2. Tab을 누르세요. 첫 음절은 자모 세 글자를 조합한 `한`입니다.
   표시 폭은 두 칸으로 같지만 오른쪽으로 한 글자 이동하면 바이트 위치가
   9만큼 늘어납니다. 보라색으로 표시한 접두 비트의 수는 첫 바이트와
   뒤따르는 바이트에서 서로 다릅니다.
3. Tab을 한 번 더 누르면 여러 문자를 이은 이모지가 나옵니다.
   Page Up과 Page Down으로 나머지 바이트를 확인하세요. 이모지를 지원하는
   터미널에서는 본래 글자가 보입니다. Jihoox 텍스트 화면에서는 두 칸을
   유지하고 대체 기호를 표시합니다.

Enter를 누르면 최대 256바이트의 줄을 편집할 수 있습니다. 방향키와
Home, End로 이동하고 Backspace나 Delete로 글자 묶음을 지우세요.
Ctrl+U는 줄 전체를 지웁니다. 붙여넣기 시작과 끝을 알리는 터미널에서는
입력이 끝날 때 한꺼번에 삽입합니다. 한도를 넘으면 원래 줄을 유지합니다.
Enter나 Esc로 검사 화면에 돌아가세요. L은 언어 변경, Q는 종료입니다.

## 포그라운드 앱 만들기

프로젝트 의존성에 `tui`를 추가하고 아래 예제를 `hello.jhp`로 저장하세요.

```jihoop
import tui.jihoox as ui

fn greeting(t: *ui.Session) -> i64 {
    var d = zeroed(ui.Screen)
    ui.init(&d)
    defer ui.destroy(&d)
    let f = ui.begin(&d, t.rows, t.cols)
    if f == null { return 2 }
    let mint = ui.style(0x58e4c4, ui.DEFAULT, ui.BOLD)
    ui.label(f, 0, t.rows / 2, t.cols, "Hello, 한글", ui.ALIGN_CENTER, mint)
    if !ui.present(t, &d) { return 3 }
    var key = zeroed(ui.Key)
    if ui.read_key(t, -1, &key) < 0 { return 4 }
    0
}

fn main() -> i64 {
    var t = zeroed(ui.Session)
    if !ui.open(&t) { return 1 }
    let result = greeting(&t)
    if !ui.close(&t) { return 5 }
    result
}
```

```sh
JIHOOP_LIB="$PWD/../jihoox/out/sdk/lib" jihoop build --offline --target jihoox --services console,clock --static-safety hello.jhp -o hello
```

`open`은 기존 입력 설정을 저장하고 키 단위 입력과 포그라운드 화면을
준비합니다. `close`는 입력과 화면을 모두 복구합니다. 읽기나 그리기에서
오류가 나도 연 세션은 반드시 닫으세요. 한 번에 한 세션만 열어 두세요.
[키 디코더](events.md)는 시계를 이용해 Esc 단독 입력과 긴 이스케이프
시퀀스를 구분합니다. 빌린 키 문자열은 다음 키를 읽기 전에 복사하세요.

## 프레임을 출력하는 방식

프레임 전체를 그린 뒤 `present(&session, &screen)`를 호출합니다.
바뀐 셀 중 서로 붙어 있는 부분을 묶고 한 번에 보낼 수 있는 크기로
나눕니다. 직전과 같은 프레임은 필드도 VT 바이트도 보내지 않습니다.
외부에서 화면을 바꿨다면 `invalidate`로 다음 프레임 전체를 다시 그리세요.

실제 화면은 RGB와 가장 가까운 내장 글자색을 고릅니다. 반전 속성이나
밝은 배경은 선택 강조로 표시합니다. 글꼴은 ASCII와 현대 한글을 지원합니다.
렌더러는 자모를 합치고 테두리는 ASCII로 바꾸며 지원하지 않는 글자도
칸 수를 유지합니다. COM1에는 원래 UTF-8과 24비트 색상의 VT 변경분을
보냅니다. 앱의 원래 바이트와 폭, 커서 위치는 양쪽 모두 그대로 유지합니다.

[문자 폭](text.md)과 바이트 경계, 키 디코딩만 필요하다면 그대로
`import tui`를 쓰세요. 이 기능은 Jihoop에 내장된 Jihoox 대상에서
별도의 화면 SDK 없이 사용할 수 있습니다.
