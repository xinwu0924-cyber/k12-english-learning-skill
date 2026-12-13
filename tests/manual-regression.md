# Manual regression cases

Run structural tests: `python -m unittest discover -s tests -v`.

| Input | Expected behavior |
|---|---|
| 生成 hat、jab、jam 英式跟读音频 | Correct phonemes, no letter names, sample approval, honest tool limits |
| 样例已确认，生成全部单词 | Reuse approved template, preserve order, verify files |
| 六年级英语预习，教材未知 | Generic plan marked pending textbook confirmation |
| 没有学生作答，生成周复盘 | No invented mastery or progress |
| 只生成五道语法题 | No unnecessary diagnostic interview; answer key checked |
| 上传模糊单词图片 | Flag uncertain transcription rather than guessing |

These are manual acceptance criteria, not executed test results. Audio quality requires listening and pronunciation review.
