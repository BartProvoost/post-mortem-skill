# The measurements behind the rules

`SKILL.md` and `gates.md` state each rule with its tell; the incident or count that produced it is here, under the number in brackets after the rule. Open this file when you want the evidence, or before you change or drop a rule. All counts come from one user's sessions on two machines, so they show that a failure happens, not how often it will happen elsewhere.

**A new measurement about this skill goes here, as a new case or as a line under an existing one. `SKILL.md` changes by at most one sentence per finding.**

## Case 1 - corrections and mid-turn messages left out (Step 1, Done when)

Over 101 post-mortem reports, 18 left out a correction that was in the session. Messages the user sent while a turn ran, 294 in 57 of those sessions, were invisible to the tool that listed the turns, and some of them were corrections aimed at a running post-mortem.

## Case 2 - a guard that keeps refusing is not a guard that works (Step 2, read 9)

Over 19 sessions, one guard on piped commands refused 74 times, while each session's report called it working. Refusals had been recalled, not counted.

## Case 3 - a mechanism named from its summary (Step 4, quote the line)

One proposal named a sync script as the mechanism from its row in an index; the script skips exactly the dirty working tree it was proposed for. Another said a brief asks for a label that the brief forbids.

## Case 4 - a search for your own words (Step 4, still open)

A search for the finding's own wording missed a rule that was written in other words. The existing rule was proposed again and the user approved a finding that was already closed.

## Case 5 - a fix tested on a look-alike (Step 4, prove on the exact trace)

A fix tested on a sentence that resembled the original still failed on the reply it came from. In another session, one file's fix left two sibling scripts with the same bug.

## Case 6 - findings summarised (Step 6, show every finding in full)

2026-10-19: a report's findings were summarised in four lines under a standing instruction to answer briefly. The user asked why the report was no longer shown.

## Case 7 - findings carried out without a go (Step 6, pre-authorised runs)

Reports written while the findings were being carried out carried a Proof line 1 time in 6, against 3 in 3 when proposing. On a second machine, 26 of 26 such reports were built first and summarised afterwards inside the run's closing message, where the user answered the run's question and never saw the findings. This is why the format is checked by `scripts/check_report.py` instead of described.

## Case 8 - the cost of a gate on a clean run (gates.md, the gate's own cost)

A refusal whose bypass had been named correctly moved about thirty hand-written rows into every later run. That cost, not the bypass, was the one that recurred.

## Case 9 - the skill grew by reviewing itself (Step 4, a new instance is a case)

2026-11-17: after some three months of post-mortems on post-mortems, `SKILL.md` held 4.118 words, 1.100 of them in Step 4, with eight measurements inline. The rule that an instruction file may not grow net applied to every file except this one. The measurements moved here and the material on checks to `gates.md`. The same review found that the report check refused a finding from a chat with no project files, which the fallback promised to support; the check now accepts *no destination: delivered as text*.

## Case 10 - the still-open read ran on a stale tree (Step 4, check that a finding is still OPEN)

2026-11-23: a finding said a test still started `bash` by bare name and proposed `shutil.which("bash")`. The still-open read ran in a worktree last synced hours earlier; origin already held two commits from another session that had fixed the test and added a check refusing the pattern. The proposed fix was also wrong: started from PowerShell, `shutil.which("bash")` returns the WSL launcher too. The finding turned out to be closed only when the user's go triggered a sync. The read is only as current as the tree it reads.

## Case 11 - a sleeping PC read as a slow script (Step 2, efficiency)

2026-12-08: a post-mortem found 107,1 minutes of silence after `post-fold-regen.py` and filed a BACKLOG item to time that script. A later post-mortem found the same 107,1 minutes from the same minute in a different session after a different command (`theme_fold.py probes`, 34 s when re-run), and no session on the PC wrote for 105,4 of those minutes: the machine had been idle. `session_turns.py gaps` measured one transcript only. It now labels a gap of 10 minutes or more as machine-wide when the whole PC was silent for most of it.

## Case 12 - a lettered choice counted as settled because it was written down (Step 2, open ends)

2026-12-09: a post-mortem of a session that set up a new API credit pool closed with *Open ends: none*. In that session the user had answered a lettered round with a choice to send all reading work to that pool, and the answer existed only in a free-text note field of the pool file; six scripts and the queue still routed reading work elsewhere, and the API tally showed 0 calls. The report had checked the one action addressed to the user, not each lettered choice. A second post-mortem of the same session found it the same day, and the routing was built.

## Case 13 - corrections to a skill left no test behind (Step 4, prove a change)

2026-12-10: a check of a consultancy's agent playbooks against this installation found their rule that every correction becomes a test case, run before any agent change. The installation had the method (an eval-case harvester that admits a case only when its assertions fail on the wrong output) but 2 of 45 own skills had an evals folder, because a post-mortem proved a skill edit on the session's trace and then let the proof go with the session. The Proof line now asks for a harvested case where the harvester exists.

## Case 14 - a proposed check whose trace does not hold its input (Step 4, prove a change)

2026-12-13: a post-mortem proposed a commit check that follows a status line to another repository's backlog item through the commit sha the line cites, with a Proof line promising that a replay of the traced note would fire on that sha. The user chose that option. While building it, a grep of the traced note found no sha at all, only a backticked file name; the check had to be widened to file names before it caught its own trace. The Proof line had described the replay without running the one grep that would have shown it could not succeed. Step 4 now asks for that grep before a check is proposed.

## Case 15 - a gate's cost measured over the files of the finding (Step 5, the gate's own cost)

2026-12-13: the same session measured the new check at 0 hits over the 22 files the finding was about, while the check read every staged Markdown file. Its own first commit refused with 5 hits on change logs and the report, which describe a wait rather than hold one. Measured over all 268 files of the classes it then read, 0. `gates.md` now names the population: every file class the check reads.

## Case 16 - a new mechanism proven only in the easy state (Step 4, prove a change)

2026-11-08, found at a later post-mortem of the same session: a post-mortem built a commit flag that pulls, commits and pushes, and proved it with two fixtures in which the other writer had pushed a DIFFERENT file than the one being committed. At its first real commit, the same session, the remote had changed the same register the commit changed, and the flag stopped on *Your local changes to the following files would be overwritten*; it was fixed by hand and then in code. In that repository every commit touches the two log files every other writer touches, so the fixture had tested the exception. Step 4 now asks to prove a new mechanism in the state its first use will meet.

## Case 17 - an instruction that keeps being ignored, asked of the session that ignored it (Step 3)

2026-12-15, an outside measurement, not one of this installation's sessions: a skill-repo check of last30days-skill (Matt Van Horn and contributors, MIT, 2026) found a release in which five failing model sessions were shown their own output and asked why. Their answers named four causes (a read cap abandoned instead of read in chunks, a tool reminder read as mandatory, prior beliefs about the subject, the wrong copy of a file found first), and each fix was structural. Self-reports are unreliable, so the answer is a hypothesis; the fix it suggests still has to move a count. One of the four causes already has a mechanism here, a helper that reads a large file by section. Step 3 now names this move for an instruction that keeps being ignored.

## Case 18 - a Proof line nobody reads back (Step 3, did earlier fixes hold)

2026-12-16: 245 of the 284 files in `references/post-mortems/` carried a Proof line, the sentence that says how one will see that the fix works, and no step of this skill or its references read one back. So the skill could tell that a cause had returned, never that a fix had worked. The read is limited to three reports because one much-named guard occurs in 148 of them.

## Case 19 - an action the user never confirmed (Step 2, read 14)

2026-12-17: a session handed the user a SQL statement to remove 33 temporary rows and then moved on to the next request. The user never said it had run, a compaction summary carried it as still to do, and only a later read of the table (0 rows) showed it was done. Read 14 asked for unanswered questions and for promises of the agent, so an action waiting on the user fell between them. The user chose actions only: an ignored warning is left out, because the session cannot see what was read and the list would fill with guesses.
