# 모듈과 실행 환경

`import "@std/csv.jhps" as csv`로 모듈을 가져온 뒤 `csv.csv_parse("a,42")`를
호출하면 `[["a", "42"]]`를 얻습니다. 하나의 함수만 필요하다면
`import "@std/csv.jhps" { csv_parse }`로 직접 가져오세요.

## 표준 모듈

| 모듈 | 사용 예제 |
| --- | --- |
| [argparse](../../lib/std/argparse.jhps) | [명령줄 인자](script.md#명령줄-인자) |
| [csv](../../lib/std/csv.jhps) | [CSV 읽기와 쓰기](script.md#csv-읽기와-쓰기) |
| [datetime](../../lib/std/datetime.jhps) | [날짜와 시각](script.md#날짜와-시각) |
| [itertools](../../lib/std/itertools.jhps) | [스트림 처리](script.md#스트림-처리) |
| [path](../../lib/std/path.jhps) | [경로와 파일 검색](script.md#경로와-파일-검색) |
| [re](../../lib/std/re.jhps) | [정규식](script.md#정규식) |
| [statistics](../../lib/std/statistics.jhps) | [기술 통계](script.md#기술-통계) |
| [testing](../../lib/std/testing.jhps) | [명령 실행 검사](script.md#명령-실행-검사) |

## 구현 읽기

[내장 함수 표](../../lib/std/script/signatures.jhp)에 함수 이름과 인자 수, 키워드를
정의합니다. [실행부](../../lib/std/script/builtins.jhp)는 연산 타입을 패턴 매칭하며
처리하지 않은 경우가 있으면 컴파일러가 검출합니다.

[컴파일러](../../compiler/script/compiler.jhp)는 소스를 바이트코드로 바꿉니다.
[가상 머신](../../lib/std/script.jhp)이 바이트코드를 실행하고, [네이티브 연결 코드](../../compiler/script/link.jhp)가
공개된 `.jhp` 함수를 연결합니다. 아래 레퍼런스에는 이 구현에서 쓰는 jihoop 선언이 나옵니다.
