# STATUS — strong-snc (R02 중 반례꾼 중지, 2026-12-27)

## 확정
- 강한 Seymour 추측은 거짓 (Dzitsoev 36점, Bai–Li–Park v2 Remark 3.1). [계산 확인] 오케스트레이터 재검증: 독립집합·전이 blow-up 모두 강한 점 0개, δ+=13.
- 현재 문제: 최소 out-차수 문턱 k* (problem.md). 5 ≤ k* ≤ 12 (하한은 Bai–Li–Park 정리에 의존, 증명 미검증).

## 미검증 (researcher1 주장)
- δ+=6 부분 증명: 극소 위반집합 |S|=3,4 는 해결, |S|=5,6 은 일부 조건에서 해결 (library/R02-researcher1.md). 마지막 단계는 유한 전수 점검. 반례꾼 검토도 오케스트레이터 검토도 아직 없음.
- R01: ν(x) ≥ (δ+1)/2 등 (library/R01-researcher1.md).

## researcher2 R01 주장 (오케스트레이터 미검증)
- 바탕 점을 임의 내부그래프로 치환해도 반례 유지 [증명 주장]. out-18-정규 반례 42점, n=(9,3,13,3,9,5) [계산 확인 주장].

## 중단
- researcher2(반례꾼)는 문주님이 중지. R01 보고서는 있음(library/R01-researcher2.md), R02 보고서는 없음. rooms/researcher2/ 의 코드는 미완·미검증.

## 다음 후보
1. R02-researcher1 증명의 단계별 검토.
2. δ+ ≤ 12 반례 구성 (문주님 지시가 있을 때).
