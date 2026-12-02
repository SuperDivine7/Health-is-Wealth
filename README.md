# Health is Wealth
## Project Description

This is my project created for my module, Data-Centric Programming.

Health is Wealth is a general health tracker I've created in which I will use my personal data to uncover relationships between different factors over time and gather information on cyclic health habits. 
This project endeavours to collect and analyse my personal data, including my caloric intake, weight, time spent active (minutes), time spent sleeping (hours), and mood.

I hope that I will be able to use these patterns to make changes in my personal life for the betterment of my personal development goals.

## Questions
How does my mood affect my caloric intake?

Does my mood change based on activity level?

Is there a relationship between hours of sleep and weight?

## Data Dictionary

| Column | Data Type | Data Description
|-----------|-----------|-----------|
|Date | Date | YYYY-MM-DD |
|Time | Time | HH:MM |
|Calories | Int | Number of calories consumed in a single day |
|Weight | Float | Measured in kilograms |
|Sleep | Float | Measure in hours |
|Activity | Int | Measured in minutes|
|Mood | Int | Measured on a scale of 1 to 5, where 1 = Very bad, 3 = Neutral and 5 = Very good |
|Screen Time | Float | Measured in hours |

## Analysis

### Answering my questions

After collecting my data the first question I have prepared to answer is:
How does my mood affect my caloric intake?

Using pandas and matplotlib, I sought out different ways of my data. I created a graph for each of my questions.

Here is a bar chart comparing the average caloric intake of every mood rating:

<img width="640" height="480" alt="q1" src="https://github.com/user-attachments/assets/20be047e-b992-4ab8-bf17-8f5acb8d6c00" />

I used a bar chart to compare the affects of my average calorie consumption.

My hypothesis was that my results would show that a lower mood would contribute to a higher caloric intake and that a higher my mood meant a more regular my caloric intake would be.
As you can see in the data, the former is shown to actually be the case. However, what I was not expecting was the dip displayed in the middle of the chart and the higher caloric intake after it. 

<img width="711" height="246" alt="Screenshot 2026-12-02 044857" src="https://github.com/user-attachments/assets/b2cc024c-97dc-46fe-a274-355aafb3f13e" />

This shows that there was quite a weak correlation of -0.31 between mood and caloric consumption. The high standard deviation for 4 shows a lack of consistency with inputs.

I found quite a few limitations with this data:

* The number of entries for each category of mood were not evenly distributed. I had no caloric intake entries for 5 and only 2 for 1. In fact, 52% of my data has a mood rating of of 3. This makes the average for mood at 3 far more credible.
* Correlation does not define causation.
* Human error when collecting data.

Overall, the concluding implication is that I do consume more calories when I am in a lower mood, confirming my hypothesis. The limitations explained make me unable draw trustworthy conclusions about the relationship between mood and calories.





















