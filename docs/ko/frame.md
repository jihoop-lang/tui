# 첫 프레임 그리기

[카탈로그](start.md)가 있는 컴파일러로 `project.jhp` 옆에서 `jihoop add tui`를
실행하면 `main`의 커밋을 고정합니다. 태그를 선택하려면
`jihoop add tui git https://github.com/jihoop-lang/tui.git tag v0.3.0`을
사용하세요. 이웃한 저장소는 `jihoop add tui path ../tui`로 연결하세요.
아래 코드를 진입 파일로 저장하고 UTF-8 터미널에서 `jihoop run`을 실행하세요.
키를 누르면 돌아옵니다.

```jihoop
import tui as ui

fn main() -> i64 {
    var term = zeroed(ui.Session)
    if !ui.open(&term) { return 1 }
    var display = zeroed(ui.Screen)
    ui.init(&display)
    let f = ui.begin(&display, term.rows, term.cols)
    if f != null {
        let ink = ui.style(0x8edacb, ui.DEFAULT, ui.BOLD)
        ui.label(f, 0, 0, f.cols, "Hello, Jihoop!", ui.ALIGN_CENTER, ink)
        if ui.present(&display, 1) {
            var key = zeroed(ui.Key)
            ui.read_key(&term, -1, &key)
        }
    }
    ui.destroy(&display)
    if !ui.close(&term) { return 1 }
    0
}
```

`ui.box`는 반환값이 없는 그리기 콜백으로 쓸 수 있어요.
`ui.label` 앞에 `ui.box(f, 0, 0, f.cols, 3, ink)`를 넣고 레이블을 `1`번 행으로
옮겨 테두리를 그려 보세요. 너비나 높이가 두 칸보다 작으면 그리지 않습니다.

## 다음 프레임 그리기

화면 객체를 유지한 채 다시 `begin`을 호출하고 전체를 그린 뒤 `present`로 출력합니다. 같은 프레임은 0바이트를 출력합니다. 다른 프로그램이 터미널에 출력했다면 `invalidate`를 호출하세요. 가로와 세로는 각각 1~4096칸이며 전체는 최대 1,048,576칸입니다.
