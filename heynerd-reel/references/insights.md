# Performance review

Collect the reel's goal and screenshot or typed figures. Use supplied metrics only. Redact usernames and DMs. Record post age and length, organic versus boosted distribution, hook, topic and audience. Transcribe uncertain values for confirmation. Never replace a blank with zero.

To calculate manually, divide shares or saves by accounts reached and multiply by 100. Use average watch seconds divided by clip length times 100 as a rough viewing-depth indicator. Replays can lift it above 100 percent. It does not measure how many people reached the end. A zero denominator has no rate. Use the platform's displayed average. Do not divide by reach to invent watch time.

Optional Python 3 helper, run from the skill folder with a local CSV. Fictional example:

    reel,age_hours,length_s,avg_watch_s,reach,shares,saves
    fan-a,48,25,12,1000,20,15
    fan-b,48,25,16,800,24,8

    python scripts/insights.py report.csv

Here A gets 2 shares and 1.5 saves per 100 reached. B gets 3 and 1 respectively. Viewing depth moves from 48% to 64%. B leads on share rate, A on save rate. The data cannot establish why.

Compare similar durations, topic, audience and ages. If retention is available, map the first unusual drop to an exact shot. Otherwise make no timestamp claim. For a drop before proof, test moving the proof earlier. For saves but few shares, test a more recognizable use case. Pick one change, hold other choices stable, pick one metric and one observation window before posting. Deliver observation | possible reason | alternative explanation | next experiment | review date. Keep actual metrics outside the public repository.
