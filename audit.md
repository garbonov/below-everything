# Performance rules and audit (Claude + Gemini, 2026-12-31)
Metrics in Metricool `getAnalyticsDataByMetrics`, brandId 9464063: YTVP17 title, YTVP05 url, YTVP06 views, YTVP07 watch minutes, YTVP08 average view duration, YTVP09 likes, YTVP11 comments, YTVP12 shares (videos published in range); YTEV01 subscribers; YTTS01/02 traffic sources. Click-through rate exists only in YouTube Studio (weekly meeting). Empty values mean no data yet, not zero.

## Decision rules
- First 6 long videos: log numbers only. Do not drop a format, small samples mislead.
- Title or thumbnail: change only when a video is at least 7 days old, there are at least 3 long videos, and its views are under half of the channel median. One change per video, change title OR thumbnail, never both. Log it and compare after 7 days.
- Sequel: at least 14 days old, 500 views, twice the median views, and average view duration at least 40 percent of its length.
- Drop a sub-topic: 3 videos in a row under half the median AND average view duration under 30 percent, with at least 300 views together.
- Publish time: stay at 15:20 Asia/Jakarta until 5 uploads in a row succeed. Then test 20:00 on two Shorts. If the quota blocks either, go back.
- Always write one diagnosis and one action, with the numbers behind it. Never invent a reason: write "unknown" when the data does not show it.

## Weekly monetisation risk audit
1. Do the last 4 videos look different in structure, framing and objects?
2. Does each script add its own comparison, calculation or point of view, not a summary of one page?
3. Does the voice sound flat at tense moments? Vary pace, pauses and sentence length.
4. Does every number, name and date have a source in the episode's `facts.md`?
5. AI declared, title and thumbnail honest, no strike, claim or warning?
A failed check is fixed before the next video is published.
Known open risk (Gemini): a synthetic voice and no human approval raise the chance that YouTube refuses monetisation. The owner chose this; tell him if YouTube signals a problem.
