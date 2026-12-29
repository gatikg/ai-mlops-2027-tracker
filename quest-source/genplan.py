"""Write library/PLAN-30-SEP-2027.md from plan/plan.json and plan/slots-2027.json."""
import json,datetime as d
P=json.load(open('plan/plan.json'));S=json.load(open('plan/slots-2027.json'))
f=lambda s:(lambda x:f"{x.day} {x:%B}")(d.date.fromisoformat(s))
o=["# The plan: 1 January to 30 September 2027","",
"**12 levels, three weeks each, plus three catch-up weeks. Applications start on 1 October.** It's built for about 9.5 hours a week beside a full-time job, the pace in your own tracker.","",
"This plan is locked. New 2027 topics go into the slots at the bottom, so the levels never move.","",
"## The levels","","| Level | Dates | You build | Exam |","|---|---|---|---|"]
for l in P['levels']:
    o.append(f"| **{l['n']}. {l['name']}** | {f(l['start'])} to {f(l['end'])} | {l['build']['title']} | {l['exam']['code']+' by '+f(l['exam']['by']) if l['exam'] else ''} |")
o+=["","Levels 4 and 8 include a catch-up week, and the last week of level 12 is for finishing touches.","",
"## Where your hours go","","| Per three-week level | Hours |","|---|---|","| Building the project | 12 to 14 in most levels |","| Learning topics | 8 to 12 |","| Interview practice | 4 to 6 |","| The 2027 slot | 2.5 |","",
"Exam levels trade some building for exam practice. These are my estimates. If a topic is already familiar, prove it with the test on the level page and move on.","",
"## When you fall behind","",
"You will at some point. A level counts as **cleared** once its essential topics, project and exam are done. So, in this order:","",
"1. Use the next catch-up week","2. Skip topics marked *Good to have* and *Just recognise*","3. Move the exam to the next level, but keep the project","4. Drop the small builds in levels 5 and 9","",
"**Never drop** projects 1, 3 and 4, or interview practice.","",
"More than three weeks behind? Cut project 6 to a write-up with your numbers from a smaller test.","",
"## Bosses: the tough extras","",
"They don't fit inside 9.5 hours a week. Take one when you're ahead, on holiday, or after September. **My four picks** are marked.","",
"| Boss | Hours, roughly | Cost | Fight it after |","|---|---|---|---|"]
for b in [x for x in P['bosses'] if x['kind']!='Skill']: o.append(f"| {'**Pick.** ' if b.get('pick') else ''}{b['title']} | {b['hours']} | {b['cost']} | {b['after']} |")
o+=["","## Skill certificates","","Short courses from the people who make the tools. Few job ads name them. They teach you something real and give you something to show, so take the picks beside the level they match.","","| Certificate | Hours, roughly | Cost | Fits level |","|---|---|---|---|"]
for b in [x for x in P['bosses'] if x['kind']=='Skill']: o.append(f"| {'**Pick.** ' if b.get('pick') else ''}[{b['title']}]({b['url']}) | {b['hours']} | {b['cost']} | {b['fits']} |")
o+=["","## Slots for new 2027 topics","","Each level keeps 2.5 to 3 hours free for something new. A monthly check fills the next empty slot.","","| Level | Topic | What to do |","|---|---|---|"]
for s in S['slots']: o.append(f"| {s['level']} | {s['title'] or 'Open'} | {s['do'] or 'Decided nearer the time'} |")
o+=["","**The rules**","","1. Something new enters only if it's in several job posts, or a tool you use adopts it","2. It goes into an empty slot, or replaces a slot topic. It never changes a level","3. The one exception: if an exam is retired or renamed, its official replacement takes its place","",
"## Hackathons and competitions","","Enter two or three this year. Use the catch-up weeks, and enter with something you're already building. The **Hackathons** page on the site lists events and lets you add your own. They're extra, so they never change a level.","","## Dates for your calendar","","| Date | What |","|---|---|","| 3 to 16 February | [LFX Mentorship applications](https://certdirectory.io/blog/lfx-mentorship-2027-term-1-dates-and-how-to-apply), if you want a paid open-source mentorship |","| 15 to 30 March | [Google Summer of Code applications](https://www.masaischool.com/resources/google-summer-of-code-2027-guide). Hard to combine with a full-time job |","| 30 March | [MCP's next release](https://modelcontextprotocol.io/development/roadmap), if it holds |","| Around mid-May | Most duties under India's DPDP Act start |","| 9 to 10 September | [KubeCon India, Bengaluru](https://www.beri.net/events/kubecon-cloudnativecon-india-2027). Check the official site before booking |","| 28 September | Expected MCP autumn release |","",
"## What this can and can't promise","",
"I checked it against job posts, the two exams' official skill lists and your first tracker. The results are on the **Am I ready?** page. It covers what those asked for on 29 December 2026.","",
"No plan can promise a job, or predict everything 2027 brings. It also can't replace years of experience where a post insists on them. What it gives you is measured projects, two exams employers name, merged work in public projects, and practice explaining it all.",""]
open('library/PLAN-30-SEP-2027.md','w').write("\n".join(o))
