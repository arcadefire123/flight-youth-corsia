# MANIFEST - carbon_project 전체 파일 목록

총 194개 파일 (이 파일 포함, `runs/` 폴더 제외). 최종 정리 기준. `8_classifier/runs/`의 AI 실행 결과는 아래에서 따로 설명합니다. `7_qualitative/runs/`(정성 검증 AI 실행 결과 16개 폴더)는 이 보관본에 들어 있지 않으며 원본은 팀장 PC에 있습니다.

확인: `engine/` 폴더에서 `python check_all.py` (14항목 통과). 프로그램을 한 번 실행하면 생기는 `__pycache__` 폴더는 목록에 없어도 정상입니다. `runs/`(AI 실행 결과 원본)와 `7_rag/vectordb/`(벡터 DB, 처음 실행 때 자동 생성)는 저장소에 넣지 않습니다. RAG 실행 결과 사본은 `7_rag/results/`에 있습니다.

| 경로 | 크기 | 설명 |
|---|---|---|
| `.gitignore` | 0.6 KB | GitHub에 올리지 않을 파일 규칙 |
| `0_scope/stage0_scope.md` | 5.8 KB | 0단계 범위 확정 |
| `11_dummy_documents/README.md` | 3.1 KB | 가상 제출 서류 세트 안내 (만든 방법, 앞뒤 확인, 알려 둘 점) |
| `11_dummy_documents/가상서류세트_칸별값_v1.xlsx` | 56.0 KB | 835칸의 값·분류(데이터/계산/가정)·내용 |
| `11_dummy_documents/가상서류세트_현황_v1.xlsx` | 41.4 KB | 서식 입력 칸 385개 분류 현황 |
| `11_dummy_documents/한빛항공_1.1_EMP_v2.0.xlsx` | 616.1 KB | 가상 모니터링 계획서 |
| `11_dummy_documents/한빛항공_2024-2026_1.5_EUCR.xlsx` | 330.0 KB | 가상 배출권 취소 보고서 2024~2026 |
| `11_dummy_documents/한빛항공_2024-2026_1.6_VR_배출권취소보고서검증.xlsx` | 72.5 KB | 가상 검증보고서 (배출권 취소 보고서) |
| `11_dummy_documents/한빛항공_2024_1.2_ER.xlsx` | 519.4 KB | 가상 배출량보고서 2024 |
| `11_dummy_documents/한빛항공_2024_1.3_CEF.xlsx` | 43.5 KB | 가상 적격연료 신고서 2024 |
| `11_dummy_documents/한빛항공_2024_1.6_VR_배출량보고서검증.xlsx` | 73.4 KB | 가상 검증보고서 (배출량보고서) |
| `1_document_map/calc_spec_v1.md` | 26.7 KB | 계산 사양서 C-01~C-12 |
| `1_document_map/field_master.xlsx` | 286.2 KB | 항목 카탈로그 v1 (6단계 검수·합의 반영, 667건, 변경기록 탭 포함) |
| `1_document_map/stage1_document_map_easy.md` | 4.6 KB | 단계 설명(쉬운 판) |
| `2_verification_rules/stage2_verification_rules_easy.md` | 4.4 KB | 단계 설명(쉬운 판) |
| `2_verification_rules/verification_rules_v1.md` | 34.5 KB | 검증 규칙 78건 (v1.13, §5.1 종합점수) |
| `3_dataset/dataset_spec_v1.md` | 14.2 KB | 가상 데이터셋 설계서 |
| `3_dataset/stage3_dataset_easy.md` | 4.5 KB | 단계 설명(쉬운 판) |
| `4_calc_engine/stage4_calc_engine_easy.md` | 5.0 KB | 단계 설명(쉬운 판) |
| `5_verify_engine/stage5_verify_engine_easy.md` | 6.4 KB | 단계 설명(쉬운 판) |
| `6_goldenset/expert_request/골든셋_작성양식_v1.xlsx` | 20.8 KB | 전문가 의뢰용 작성 양식 초안 (50건: 필수 30·추가 20) |
| `6_goldenset/expert_request/박사님_검토요청_안내와결과요약.pdf` | 291.5 KB | 검토 요청 안내와 결과 요약 (예비 자료) |
| `6_goldenset/expert_request/박사님_검토요청_질문표.xlsx` | 18.0 KB | 전문가(박사님·멘토님) 검토 요청 질문표 (핵심 질문 8개 + 선택 탭) |
| `6_goldenset/expert_request/의뢰서_초안.md` | 3.8 KB | 교수님·멘토님 검토 요청 메일과 의뢰 내용 초안 |
| `6_goldenset/goldenset_compare_v1.xlsx` | 30.2 KB | 4명 견본 비교표·합의 회의 안건 |
| `6_goldenset/goldenset_meeting_v2.xlsx` | 38.5 KB | 합의 회의 파일 (결정 10개 기록) |
| `6_goldenset/goldenset_pilot_1.xlsx` | 277.0 KB | 골든셋 견본 작업 파일 (팀원 1, 작성 완료) |
| `6_goldenset/goldenset_pilot_2.xlsx` | 277.0 KB | 골든셋 견본 작업 파일 (팀원 2, 작성 완료) |
| `6_goldenset/goldenset_pilot_3.xlsx` | 277.6 KB | 골든셋 견본 작업 파일 (팀원 3, 작성 완료) |
| `6_goldenset/goldenset_pilot_4.xlsx` | 277.5 KB | 골든셋 견본 작업 파일 (팀원 4, 작성 완료) |
| `6_goldenset/goldenset_pilot_v1.xlsx` | 16.4 KB | 확정 견본 5건 (2026-10-29 합의 회의) |
| `6_goldenset/round1/stage8_goldenset_team_guide.pdf` | 88.6 KB | 골든셋 1차 작업 안내서 (팀원 배포용) |
| `6_goldenset/round1/골든셋_1차_팀원1.xlsx` | 19.5 KB | 골든셋 1차 팀원 1 작성 파일 (배포본) |
| `6_goldenset/round1/골든셋_1차_팀원2.xlsx` | 19.7 KB | 골든셋 1차 팀원 2 작성 파일 (배포본) |
| `6_goldenset/round1/골든셋_1차_팀원3.xlsx` | 19.1 KB | 골든셋 1차 팀원 3 작성 파일 (배포본) |
| `6_goldenset/round1/골든셋_1차_팀원4.xlsx` | 19.3 KB | 골든셋 1차 팀원 4 작성 파일 (배포본) |
| `6_goldenset/round1_final/goldenset_round1_final_1.xlsx` | 16.0 KB | 골든셋 1차 확정본 (팀원 1) |
| `6_goldenset/round1_final/goldenset_round1_final_2.xlsx` | 16.2 KB | 골든셋 1차 확정본 (팀원 2) |
| `6_goldenset/round1_final/goldenset_round1_final_3.xlsx` | 15.7 KB | 골든셋 1차 확정본 (팀원 3) |
| `6_goldenset/round1_final/goldenset_round1_final_4.xlsx` | 15.8 KB | 골든셋 1차 확정본 (팀원 4) |
| `6_goldenset/stage6_part2_review_guide.pdf` | 89.3 KB | Part 2 매핑 검수 작업 순서 (팀원 배포용) |
| `6_goldenset/stage6_team_guide.pdf` | 150.7 KB | 6단계 팀원 작업 안내서 (배포용, v4) |
| `6_goldenset/판정기준_v1.2.md` | 26.9 KB | 판정 기준 v1.2 (기준 13개, 기준 13 정정 반영) — 최종 |
| `6_goldenset/판정기준_v1.2.pdf` | 501.4 KB | 판정 기준 v1.2 PDF |
| `6_goldenset/판정기준_v1.md` | 17.2 KB | 판정 기준 10개 (합의 회의 결과) |
| `6_goldenset/판정기준_v1.pdf` | 103.7 KB | 판정 기준 PDF (외부 전달용) |
| `7_qualitative/e5_final_numbers_v1.json` | 13.8 KB | 정성 검증 최종 결과 보고서의 수치 모음 (요약 파일에서 코드로 추출) |
| `7_qualitative/e5_final_report_v1.md` | 24.7 KB | 정성 검증 AI 최종 결과 보고서 (7단계 E5, 수치 갱신 대기) |
| `7_qualitative/opinions/정성기준표_의견_팀원1.xlsx` | 38.9 KB | 팀원 1의 기준표 의견 |
| `7_qualitative/opinions/정성기준표_의견_팀원2.xlsx` | 39.1 KB | 팀원 2의 기준표 의견 |
| `7_qualitative/opinions/정성기준표_의견_팀원3.xlsx` | 39.1 KB | 팀원 3의 기준표 의견 |
| `7_qualitative/opinions/정성기준표_의견_팀원4.xlsx` | 38.6 KB | 팀원 4의 기준표 의견 |
| `7_qualitative/qual_testset_answer_key_v1.md` | 147.3 KB | 정성 검증 시험 세트 정답표 해설 |
| `7_qualitative/qual_testset_seeds_for_team_v1.md` | 19.6 KB | 시험 세트 팀원 확인용 요약 (정답표 확인·고쳐 쓰기 안내용) |
| `7_qualitative/qual_testset_v1.json` | 203.6 KB | 정성 검증 시험 세트 66개 (충분본·부실본·정답표, 실행기가 읽는 원본. 교체된 Q04-P·Q08-T의 옛 글·결과는 보존) |
| `7_qualitative/qualitative_rubric_v1.md` | 55.5 KB | 정성 검증 기준표 (8개 규칙, 현재 v1.8: 11/8 확정본에 팀 결정 8차례 반영) |
| `7_qualitative/stage7_C_team_guide.pdf` | 95.5 KB | 7단계 C 기준표 의견 작업 안내서 (팀원 배포용) |
| `7_qualitative/stage7_update_memo.md` | 133.1 KB | 7단계 진행 메모 (채팅 C): 결정 기록, 시험 결과, 실행 명령 |
| `7_qualitative/web_qual_memo.md` | 6.9 KB | 정성 검증 (7단계) |
| `7_qualitative/web_qual_usage.md` | 13.9 KB | 정성 검증 (7단계) |
| `7_qualitative/정성기준표_합의회의_v1.xlsx` | 18.0 KB | 팀원 의견 취합과 합의 회의 결정 (19개 중 11개 합의, 8개 결정) |
| `7_rag/corpus_chunks_v1.jsonl` | 204.5 KB | 법령 조각 407개 (이전 버전, 비교용 보관) |
| `7_rag/corpus_chunks_v2.jsonl` | 206.8 KB | 법령 조각 419개 (정의 조항 호 단위, 현재 사용) |
| `7_rag/qa_testset_template_v1.xlsx` | 11.7 KB | RAG 절차 안내 (조각·양식·메모) |
| `7_rag/qa_testset_v1.xlsx` | 18.8 KB | 질문-정답 20개 (확정, 교차 확인 완료) |
| `7_rag/rag_experiment_report.md` | 14.1 KB | RAG 법령 질의응답 실험 보고서 (설계·결과·실패 분석·한계) — 최종 |
| `7_rag/results/1_검색비교_조각v1.md` | 1.7 KB | RAG 실행 결과 사본 (검색 비교·답 평가) |
| `7_rag/results/2_답평가_하이브리드_rag_full_closed.md` | 4.1 KB | RAG 실행 결과 사본 (검색 비교·답 평가) |
| `7_rag/results/3_답평가_tfidf_rag.md` | 3.6 KB | RAG 실행 결과 사본 (검색 비교·답 평가) |
| `7_rag/results/4_검색비교_조각v2_정의분할.md` | 1.5 KB | RAG 실행 결과 사본 (검색 비교·답 평가) |
| `7_rag/results/5_검색비교_조각v2_정의질문규칙.md` | 1.2 KB | RAG 실행 결과 사본 (검색 비교·답 평가) |
| `7_rag/results/6_답평가_최종_문항별.xlsx` | 15.2 KB | RAG 실행 결과 사본 (검색 비교·답 평가) |
| `7_rag/results/6_답평가_최종_하이브리드_rag.md` | 2.8 KB | RAG 실행 결과 사본 (검색 비교·답 평가) |
| `7_rag/stage7_rag_memo.md` | 13.7 KB | RAG 구현 세부 메모 (조각·검색·답·채점 규칙, 결과 요약) |
| `7_rag/tools/make_chunks_v2.py` | 0.7 KB | 조각 v1 → v2 변환 (정의 조항 호 단위 분할) |
| `7_rag/tools/make_qa_template.py` | 8.2 KB | RAG 절차 안내 (조각·양식·메모) |
| `8_classifier/card_examples_v1.json` | 1.8 KB | 항목 자동 분류기 (8단계) |
| `8_classifier/criteria_card_v1.md` | 3.8 KB | 항목 자동 분류기 (8단계) |
| `8_classifier/heading_candidates_round2_v1.xlsx` | 11.0 KB | 항목 자동 분류기 (8단계) |
| `8_classifier/heading_candidates_v1.xlsx` | 8.9 KB | 항목 자동 분류기 (8단계) |
| `8_classifier/heading_ids_v2.txt` | 1.0 KB | 제목 줄 ID 목록 176개 (견본 F0571 포함, 제외 시 175) |
| `8_classifier/stage8_update_memo.md` | 32.7 KB | 항목 자동 분류기 (8단계) |
| `8_classifier/template_cells_v1.json` | 229.3 KB | 항목 자동 분류기 (8단계) |
| `8_classifier/template_rules_v1.json` | 7.7 KB | 항목 자동 분류기 (8단계) |
| `8_classifier/tools/extract_template_cells.py` | 11.2 KB | 항목 자동 분류기 (8단계) |
| `8_classifier/tools/make_heading_candidates.py` | 10.5 KB | 항목 자동 분류기 (8단계) |
| `8_classifier/오답원인분석표_쉬운판_v1_정정.xlsx` | 37.1 KB | 틀린 58칸의 원인 분류 (최종 분포: 코드 규칙 한계 26·판정 기준 모호 17·AI 불이행 7·정답 틀림 6·기타 2) |
| `9_web_design/patch_memo_dollar_summary.md` | 2.8 KB | 웹 `$` 표시 수정 메모 |
| `9_web_design/patch_memo_xlsx_ai.md` | 11.2 KB | 웹 AI 연결·엑셀 내려받기 반영 메모 |
| `9_web_design/stage9_update_memo.md` | 15.8 KB | 공유 문서 반영 메모 (가이드북·현황 인덱스에 반영 완료) |
| `9_web_design/web_design_v1.md` | 28.7 KB | 9단계 웹 설계 — 페르소나·종합점수·화면 (v1.4) |
| `MANIFEST.md` | 17.5 KB | 이 파일 |
| `README.md` | 7.2 KB | 저장소 첫 화면 설명 |
| `corsia_project_guidebook.md` | 125.4 KB | 프로젝트 전체 가이드북 (v1.20, 처음 보는 사람용) |
| `engine/.streamlit/config.toml` | 0.1 KB | 밝은 화면 고정 (한글 금지) |
| `engine/README.md` | 16.4 KB | 엔진 실행 설명서 |
| `engine/ai_smoke_test.py` | 1.4 KB | AI 연결 시험 (7단계 A, engine 폴더에서 실행) |
| `engine/anonymize_suppliers.py` | 1.0 KB | 연료 공급사 이름 가상 표기 변환 |
| `engine/app.py` | 33.0 KB | 웹 화면 (Streamlit) |
| `engine/check_all.py` | 7.1 KB | 전체 점검 스크립트 10항목 (engine 폴더에서 실행) |
| `engine/check_qual_testset.py` | 25.0 KB | 시험 세트 점검 (AI 호출 없음, engine 폴더에서 실행) |
| `engine/classify_items.py` | 22.4 KB | 항목 자동 분류기 실행기 |
| `engine/corsia/__init__.py` | 0.1 KB | 계산엔진 코드 |
| `engine/corsia/__main__.py` | 0.0 KB | 계산엔진 코드 |
| `engine/corsia/ai/__init__.py` | 0.4 KB | AI 연동 묶음 |
| `engine/corsia/ai/client.py` | 13.5 KB | AI 호출부 (키 미출력, 사용량·예상 비용, 압축 없는 응답 요청, 모델이 받지 않는 생각·노력 조합은 호출 전 차단) |
| `engine/corsia/ai/judge.py` | 12.5 KB | 정성 검증 판정 코드: 응답 해석, 인용 확인, 최종 판정 계산 |
| `engine/corsia/ai/models.py` | 4.4 KB | 모델 별칭·가격표 (모델 교체는 이 파일만) |
| `engine/corsia/ai/prompts.py` | 6.1 KB | 정성 검증 규칙별 지시문 |
| `engine/corsia/ai/rubric.py` | 5.6 KB | 기준표 규칙·항목 구조 (코드 쪽 정의, 점검기가 기준표 문서와 대조) |
| `engine/corsia/ai/rubric_text.py` | 3.8 KB | 기준표 문서에서 규칙별 지시문 재료를 읽어 옴 |
| `engine/corsia/ai/web_qual.py` | 31.0 KB | 웹 AI 정성 검증(비용 추정·캐시·상한 $0.30) |
| `engine/corsia/cef_reduction.py` | 3.5 KB | 계산엔진 코드 |
| `engine/corsia/classify/__init__.py` | 0.4 KB | 항목 분류기 코드 |
| `engine/corsia/classify/catalog.py` | 11.1 KB | 항목 분류기 코드 |
| `engine/corsia/classify/golden.py` | 5.5 KB | 항목 분류기 코드 |
| `engine/corsia/classify/prompt.py` | 8.8 KB | 항목 분류기 코드 |
| `engine/corsia/classify/report.py` | 15.3 KB | 항목 분류기 코드 |
| `engine/corsia/classify/rules.py` | 10.9 KB | 항목 분류기 코드 |
| `engine/corsia/classify/validate.py` | 3.3 KB | 항목 분류기 코드 |
| `engine/corsia/cli.py` | 15.1 KB | 계산엔진 코드 |
| `engine/corsia/co2.py` | 4.5 KB | 계산엔진 코드 |
| `engine/corsia/constants.py` | 6.5 KB | 계산엔진 코드 |
| `engine/corsia/excel_export.py` | 18.5 KB | 결과 엑셀 내려받기 (5개 시트) |
| `engine/corsia/final_offset.py` | 3.1 KB | 계산엔진 코드 |
| `engine/corsia/fuel_use.py` | 6.3 KB | 계산엔진 코드 |
| `engine/corsia/io_utils.py` | 3.9 KB | 계산엔진 코드 |
| `engine/corsia/offsetting.py` | 2.8 KB | 계산엔진 코드 |
| `engine/corsia/rag/__init__.py` | 0.2 KB | RAG 코드 (조각 만들기·검색·답/인용 확인·채점·보고) |
| `engine/corsia/rag/answer.py` | 5.5 KB | RAG 코드 (조각 만들기·검색·답/인용 확인·채점·보고) |
| `engine/corsia/rag/corpus.py` | 10.9 KB | 법령 조각 나누기·정의 조항 호 분할·근거 ID 해석 |
| `engine/corsia/rag/qa.py` | 5.8 KB | RAG 코드 (조각 만들기·검색·답/인용 확인·채점·보고) |
| `engine/corsia/rag/report.py` | 7.2 KB | RAG 코드 (조각 만들기·검색·답/인용 확인·채점·보고) |
| `engine/corsia/rag/search.py` | 4.7 KB | TF-IDF 검색, 조문 번호 직접 언급·정의 질문 가산 |
| `engine/corsia/rag/vector.py` | 6.4 KB | 임베딩 + 벡터 DB(Chroma) 검색, 하이브리드(RRF + 규칙 고정) |
| `engine/corsia/verify/__init__.py` | 0.3 KB | 검증엔진 코드 |
| `engine/corsia/verify/consistency.py` | 14.0 KB | 검증엔진 코드 |
| `engine/corsia/verify/display.py` | 9.9 KB | 화면 표시 이름 대응표 (수치 항목·판정 보류 사유) |
| `engine/corsia/verify/documents_rules.py` | 10.7 KB | 검증엔진 코드 |
| `engine/corsia/verify/engine.py` | 10.0 KB | 검증엔진 코드 |
| `engine/corsia/verify/format_threshold.py` | 6.9 KB | 검증엔진 코드 |
| `engine/corsia/verify/qualitative.py` | 4.3 KB | 검증엔진 코드 |
| `engine/corsia/verify/rules.py` | 2.8 KB | 검증엔진 코드 |
| `engine/corsia/verify/scoring.py` | 5.5 KB | 종합점수 |
| `engine/corsia/verify/violation_text.py` | 6.3 KB | 화면용 위반 문구 (규칙 63개) |
| `engine/corsia/web_view.py` | 8.3 KB | 웹 화면용 결과 정리 |
| `engine/dataset/aircraft.csv` | 1.0 KB | 가상 데이터(한빛항공 2024) |
| `engine/dataset/boundary_cases.csv` | 2.3 KB | 가상 데이터(한빛항공 2024) |
| `engine/dataset/corsia_states_2024.csv` | 0.5 KB | ICAO 2024 CORSIA 참여국 목록 |
| `engine/dataset/document_error_log.csv` | 1.8 KB | 가상 데이터(한빛항공 2024) |
| `engine/dataset/documents.json` | 11.6 KB | 가상 데이터(한빛항공 2024) |
| `engine/dataset/documents_dirty.json` | 11.3 KB | 가상 데이터(한빛항공 2024) |
| `engine/dataset/documents_weak.json` | 10.2 KB | 서술 부실 예시 문서 |
| `engine/dataset/error_injection_log.csv` | 0.9 KB | 가상 데이터(한빛항공 2024) |
| `engine/dataset/flights_clean.csv` | 3.0 MB | 가상 데이터(한빛항공 2024) |
| `engine/dataset/flights_dirty.csv` | 3.0 MB | 가상 데이터(한빛항공 2024) |
| `engine/dataset/gen_aux.py` | 10.0 KB | 가상 데이터 생성 스크립트 |
| `engine/dataset/gen_dataset.py` | 12.6 KB | 가상 데이터 생성 스크립트 |
| `engine/dataset/gen_documents.py` | 16.4 KB | 가상 데이터 생성 스크립트 |
| `engine/dataset/gen_weak.py` | 1.5 KB | 서술 부실 예시 생성 스크립트 |
| `engine/dataset/golden_cases.csv` | 1.9 KB | 가상 데이터(한빛항공 2024) |
| `engine/dataset/params.csv` | 1.2 KB | 가상 데이터(한빛항공 2024) |
| `engine/dataset/saf_batches.csv` | 0.7 KB | 가상 데이터(한빛항공 2024) |
| `engine/dataset/saf_batches_dirty.csv` | 0.7 KB | 가상 데이터(한빛항공 2024) |
| `engine/normal.json` | 29.2 KB | 정상본 검증 결과 (웹 샘플) |
| `engine/rag_ask.py` | 2.4 KB | RAG 질문 하나 시험 |
| `engine/rag_eval.py` | 13.8 KB | RAG 질문-정답 평가 실행기 (검색 방식 --retriever·--compare, rag/full/closed 비교) |
| `engine/rag_ingest.py` | 3.1 KB | 법령 PDF를 조각 파일로 만듦 |
| `engine/requirements-rag.txt` | 0.0 KB | RAG 임베딩용 선택 패키지 (sentence-transformers, chromadb) |
| `engine/requirements.txt` | 0.0 KB | 웹 화면 설치 목록 (한글 금지) |
| `engine/result.json` | 29.2 KB | 검증 결과 샘플 |
| `engine/run_qual_eval.py` | 38.5 KB | 정성 검증 시험 실행기 (비용 상한, 재개, 재채점, 요약 보고) |
| `engine/run_web_qual.py` | 5.3 KB | 웹 AI 정성 검증 명령줄 실행 |
| `engine/score_classifier.py` | 1.1 KB | 분류기 정확도 채점 |
| `engine/test_ai_client.py` | 9.2 KB | 호출부 단위시험 10개 (AI 호출 없음) |
| `engine/test_classifier.py` | 38.9 KB | 분류기 단위시험 |
| `engine/test_qual_judge.py` | 28.8 KB | 판정 코드 단위시험 37개 (AI 호출 없음) |
| `engine/test_rag.py` | 15.9 KB | RAG 단위시험 |
| `engine/test_web_qual.py` | 24.4 KB | 웹 AI 정성 검증 단위시험 |
| `engine/tests/test_engine.py` | 14.7 KB | 자동 시험 |
| `engine/tests/test_excel.py` | 20.6 KB | 자동 시험 |
| `engine/tests/test_rag_vector.py` | 8.2 KB | 임베딩·벡터 DB·하이브리드·정의 분할 시험 7개 |
| `engine/tests/test_verify.py` | 18.8 KB | 자동 시험 |
| `engine/tests/test_web_ui.py` | 25.9 KB | 자동 시험 |
| `mentor_questions_briefing.md` | 28.5 KB | 멘토 질문 문안 + 팀 내부 브리핑 |
| `project_status_index.md` | 56.0 KB | 기술 현황·미확정 사항 누적 기록 (v3.17) |
| `reports/final_presentation/기말PT_슬라이드별_최종문구.pdf` | 493.1 KB | 기말 PT 슬라이드별 최종 문구와 수치 통일 |
| `reports/final_presentation/슬라이드19_속성별정확도_v2.png` | 210.2 KB | 슬라이드 19 속성별 정확도 그래프 |
| `reports/final_presentation/슬라이드19_오답원인.png` | 144.7 KB | 슬라이드 19 오답 원인 그래프 |
| `reports/final_presentation/카드뉴스용_RAG실행화면.png` | 22.3 KB | RAG 실행 화면 캡처 |
| `reports/mentoring_report_1_body.md` | 9.5 KB | 멘토링 보고서 1회차 본문 (연락처 제외) |
| `reports/mentoring_report_2_body.md` | 11.1 KB | 멘토링 보고서 2회차 본문 (10/6만, 웹 구현 제외) |
| `reports/overlap_check.py` | 1.5 KB | 보고서 겹침 측정 도구 |
| `reports/report_plan_memo.md` | 13.9 KB | 보고서 작성 메모 (멘토링·2주 보고서에서 웹 제작 내용 배치, 겹침 방지) |

## 실행 결과 폴더 — `8_classifier/runs/`

| 폴더 | 무엇 |
|---|---|
| `20261114-202624_ex5` | 항목 분류기 실행 결과(요약·설정·예측·호출 기록, g30은 골든셋 채점·정확도 보고서) |
| `20261115-003431_sample30` | 항목 분류기 실행 결과(요약·설정·예측·호출 기록, g30은 골든셋 채점·정확도 보고서) |
| `20261116-223349_sample30b` | 항목 분류기 실행 결과(요약·설정·예측·호출 기록, g30은 골든셋 채점·정확도 보고서) |
| `20261116-223849_full-hybrid` | 항목 분류기 실행 결과(요약·설정·예측·호출 기록, g30은 골든셋 채점·정확도 보고서) |
| `20261116-225324_g30` | 항목 분류기 실행 결과(요약·설정·예측·호출 기록, g30은 골든셋 채점·정확도 보고서) |
