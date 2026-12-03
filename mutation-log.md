# Class 2 mutation testing

## Step 2. Baseline mutation score

With mutmut 3.10.0, the clean baseline passed. The Class 1 evaluation file was excluded by the repository configuration. Of 49 mutants in `rag.py`, **40 were killed and 9 survived**, for a baseline mutation score of **81.6%**.

## Step 3. Survivor classification

| Mutant | What changed | Why did no test notice? | Kill it, or is it equivalent? |
| --- | --- | --- | --- |
| `rag.x_load_documents__mutmut_1` | Replaces explicit UTF-8 decoding with the environment's default encoding. | The tests read ASCII text, which decodes the same under both UTF-8 and ASCII. | Kill it. Read a UTF-8 file with a non-ASCII character in a subprocess whose default encoding is ASCII. On this machine, I verified that `LC_ALL=C`, `PYTHONCOERCECLOCALE=0`, and `-X utf8=0` distinguish the two behaviors. |
| `rag.x_load_documents__mutmut_3` | Changes the encoding name from `utf-8` to `UTF-8`. | Python resolves both spellings to the same codec. | Equivalent. |
| `rag.x_retrieve__mutmut_1` | Raises the default result limit from two to three. | Existing calls either pass a limit or have fewer than three matching documents. | Kill it. Omit `k` with three matching documents and assert that only two are returned. |
| `rag.x_retrieve__mutmut_8` | Changes the early return from `k <= 0` to `k < 0`. | No test exercises `k=0`. With normal input, the mutant still returns an empty list because it slices with `[:0]`. | Equivalent for the returned results on valid inputs. It does extra work at `k=0`. A test that verifies vectorization is skipped would distinguish it if that behavior is required. |
| `rag.x_retrieve__mutmut_13` | Looks for `XXempty vocabularyXX` in the exception message. | No test gives the vectorizer input with zero usable tokens. | Kill it. A punctuation-only document and question should return an empty list. The mutant lets the error escape. |
| `rag.x_retrieve__mutmut_14` | Looks for uppercase `EMPTY VOCABULARY` in the case-sensitive check. | No test reaches the exception handler. | Kill it with the same punctuation-only input. The real message contains lowercase `empty vocabulary`. |
| `rag.x_retrieve__mutmut_15` | Reverses the test for the empty-vocabulary message. | No test reaches the exception handler. | Kill it with the same punctuation-only input. This mutant re-raises the expected empty-vocabulary error. |
| `rag.x_retrieve__mutmut_16` | Checks `str(None)` instead of the exception text. | No test reaches the exception handler. | Kill it with the same punctuation-only input. The check never recognizes the empty-vocabulary error. |
| `rag.x_retrieve__mutmut_35` | Replaces similarity-first sorting with the default tuple sort, which compares filenames first. | The tie test expects alphabetical order anyway. The other tests don't assert the order of two hits with different scores whose filenames sort in the opposite order. | Kill it. For the query `appointment`, use `a.txt` containing “appointment laboratory results” and `z.txt` containing only “appointment.” The correct order is `z.txt`, then `a.txt`. |
