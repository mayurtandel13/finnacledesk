# Your interview checklist

Eight questions an interviewer is likely to ask about a project like this. At the end of each module, fill in the rows that module covers, **from your own build**: the file that does it, what you saw in a done check, and one number from the steps under a reply or from LangSmith. By the end of Module 6, this page is your script.

Page 01 copies this file into your `FinnacleDesk` project; fill it in there. Git saves it with your work, and the starters never overwrite it.

Some answers come from what **you** built, and some from the full FinnacleDesk your facilitator shows. Say which is which: "I built the claims tool; the full version adds an allow-list of tools" is a strong, honest answer.

| # | The question | Modules that give you the answer | What to point to |
|---|---|---|---|
| 1 | Walk me through your architecture. Why this many parts? | 1, 3a, 3b, 6 | The chat page, the server, `handle()`, the agent and its tools; what you would not add, and why |
| 2 | How do you know the AI's answer is right? | 2, 6 | The rule ID quoted from the search; the code that removes a made-up rule ID; your evals |
| 3 | What is the agent not allowed to do, and how is that enforced? | 3a, 3b, 4, 5 | The claims tool with no employee-ID input; the refusal before any AI call; the 4-call limit; the code deciding the claim; the manager's approval |
| 4 | What happens when the model's API fails or limits you? | 1 | Three tries with a growing wait, then an apology; the Wi-Fi done check |
| 5 | What data goes to the model, and should it? | 1, 3a | Made-up data only; keys in `.env`; the asker never taken from the message |
| 6 | Which data structure or algorithm does your system rely on, and why? | 2, 3b, 4, 5 | See the table below |
| 7 | What does one answer cost, and how slow is it? | 1 to 4, 6 | The tokens and seconds under a reply; the cost in LangSmith; why Module 3b needs two or three AI calls; the cost and latency lines in your eval report |
| 8 | What did you build, and how did you work? | All | Your Git tags; the piece you built in each module and what was given; Kiro's notes in `guide-history`; one Kiro recommendation you rejected, and why |

## The data structures and algorithms in your build (question 6)

| Module | Where | What it is | Why it matters |
|---|---|---|---|
| 1 | The retries | A wait that doubles each time (exponential backoff) | Gives a busy service room to recover |
| 2 | The handbook search | Vectors compared by similarity; the best k kept (top-k) | Finds meaning, not matching words |
| 2 | The rule-ID check | A set of the IDs the search returned | Membership is checked in one step, however many rules there are |
| 3b | The agent | A graph: a model step, a tool step, and an edge that checks the limits | The path is fixed and testable; it can't loop forever |
| 3b | The guard | A pattern match on staff IDs, before any AI call | No wording can reach the model with someone else's ID |
| 4 | The rule card | A decision table, read from a file | A limit changes without a code change |
| 4 | The duplicate check | A set of (vendor, date) pairs from the employee's earlier claims | Each duplicate check is one lookup, however many claims there are |
| 5 | The claim's life | A state machine: waiting, then approved or rejected | No claim can skip a step or go back |
| 5 | Exactly once | One conditional update, with a signature (a hash) on the link | The first click wins; a changed link is refused |

## Your notes

For each question, write two or three sentences in your own words, with one real number or file name from your build.

1.Module 1 : the application consister the page that response the input that we send through the chat box. only that part we walkthrough  in the first module.
Module 3a : e MCP server has a tool get_my_expense_claims that reads CSV files and returns JSON. It takes no inputs - the asker comes from meta, not the model.
Module 3b :The agent is a LangGraph StateGraph with two nodes  and a routing edge. The guard uses regex to detect employee IDs before any AI call.
Module 6:hat page → handler() → Gemini (RAG for handbook), claims database (rule checks), approvals (manager review)—each part handles one concern: AI interpretation, business rules, and human judgment.

2.Module 2 :   we verify the answer by checking the md files and all that are given by the ai agent when  he done task and we also manually check the working the code.
Module 6 :The eval suite runs 14 cases in replay mode checking the AI cites correct rule IDs, refuses off-topic questions, catches adversarial inputs like the poisoned receipt, and maintains 0% hallucination rate.

3.
Module 3a :The tool can't show another employee's claims. Enforced by reading asker_id from ctx.request_context.meta  and filtering the CSV to match only that ID.
Module 3b :he agent can't ask about other employees' claims or exceed 4 AI calls. Enforced by: (1) guard.py regex check before any AI call returns refusal, (2) routing edge checks ai_calls < MAX_AI_CALLS.
Module 4 : he agent cannot make AI calls, read files, query databases, or check the system clock inside decide_claim(). This is enforced by passing all needed data as function arguments, making the function pure and testable.
Module 5: he four functions in links.py can't make AI calls, read files, or access the web—they only use the data passed as arguments. This is enforced by keeping them pure Python functions that take all inputs as parameters, making them predictable and impossible for AI prompt injection to fool.

4. Module 1 :It send the empty text or rate code
 
5.Module 1: It  call the gemini api key in the module to show the output.
Module 3a :The tool's description goes to the model, listing all 9 fields  Yes - the model needs to know what data the tool returns to formulate useful answers. The asker_id never goes to the model


6.Module 2 :Vector embeddings with cosine similarity search. We convert handbook text into vectors then search by comparing the question's vector to stored vectors—similar meanings have high cosine similarity. This finds relevant policy sections even when the words don't exactly match.
Module 3b :LangGraph's StateGraph with TypedDict for state. Why: State changes only in nodes  per LangGraph's design. The state tracks conversation , steps , and counters that persist across the loop until routing ends it.
Module 4 : A set of (normalized_vendor, expense_date) tuples built once from earlier_claims. This makes duplicate detection O(1) lookup instead of O(n), and ensures consistent vendor matching by normalizing case and whitespace.
Module 5 :A set of (normalized_vendor, expense_date) tuples for duplicate detection in Module 4, and HMAC-SHA256 signatures in Module 5. The set makes duplicate lookup O(1) instead of looping through all claims. HMAC makes links unforgeable because you can't create a valid signature without the secret key, and hmac.compare_digest() compares in constant time so attackers can't guess signatures by measuring how long comparison takes.


7.Module 1:  I dont knnow the cost of the one answer but the starting api calll that are free for the certain number of the api call and the resposive is quite fast.
Module 4 : One answer costs approximately 18-50 tokens and 2-3 seconds (from test results). Module 4's decide_claim() has zero cost and near-instant response because it's pure Python code with no AI calls.
Module 6:From the eval report: ~$0.0005-$0.001 per answer (median 1,500 input / 170 output tokens) with median 3.73s latency; receipts need 2-3 AI calls so cost more.

8.Module 1:we are bulding that we have the unfinish code that we compplte using the kero softweere  and we call the gemini api key that show the output of the question that we send.
Module 2 :  Built RAG to search the finance handbook and send relevant sections to Gemini with the question, so answers cite real policy instead of making things up. Followed G.U.I.D.E. to write requirements then implement search and citations.
Module 3a:uilt receipt reader using Gemini Vision to extract vendor, date, amount, category from photos, plus detect suspicious text like "pre-approved". Followed G.U.I.D.E. to build receipt_reader.py where AI reads but doesn't decide.
Module 3b :Built confirm-correct-cancel flow so employees review what Gemini read and approve before filing. Followed G.U.I.D.E. to build receipt_flow.py and claims_store.py for the three-step process with waiting claims in the database.
Module 4:Built decide_claim() with three rules (FIN-001 meal limit, FIN-003 deadline, FIN-008 duplicates) in pure Python. Given: claim_decision.py, receipt flow, tests. Followed G.U.I.D.E. workflow; wrote all requirements, plans, and code per the classroom method.
Module 5 :Built four functions in links.py: sign() for HMAC-SHA256 signatures, make_token() to create unforgeable links, check_token() to validate them with timing-safe comparison, and record_decision() for atomic "first click wins" database updates. Followed G.U.I.D.E.: wrote requirements explaining why HMAC prevents forgery and why hmac.compare_digest() stops timing attacks, then built pure Python functions that keep the manager in control of every decision.
Module 6 :Added two eval cases to scenarios.yaml for CI testing in replay mode (zero cost); followed G.U.I.D.E. workflow with requirements, plans, checkboxes, tests, and audit trail for traceability.