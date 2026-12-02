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

## Data Collection 

Here are some pictures of me collecting my data:

<img width="200" alt="IMG_6460" src="https://github.com/user-attachments/assets/b7e99dfc-52b4-4803-8526-153569abe812" />
<img width="200" alt="IMG_6866" src="https://github.com/user-attachments/assets/30522f2f-3abb-4d78-939b-66c706467dcc" />
<img width="200" alt="IMG_6864" src="https://github.com/user-attachments/assets/f984e92d-b46c-4510-915d-0147449e821a" />
<img width="200" alt="IMG_6824" src="https://github.com/user-attachments/assets/374252b4-ea2e-4c79-a21a-7690bdb6f65b" />
<img width="200" alt="20261202_220243062_iOS" src="https://github.com/user-attachments/assets/f52cc027-4a58-4456-afea-4904cb2e8cb0" />




#### Reflections

I chose personal health stats for this project because I thought it would always be accessible for me to measure and reliable. I did encounter difficulties along the way. Such as:

* Missing data and outliers often occurred on days where I did not follow my typical routine.
* I wasn't able to accurately calculate the calories of meals I consumed that were not made by me.
* I wasn't always able to collect data at the same time/hour everyday.
* Some features I picked out were quite arbitrary in hindight.

Things like this make my end result imperfect though the utmost effort was put into maintaining the standards I did have to deal with.

## Analysis & Visualisation

### Answering my questions

#### Question 1

How does my mood affect my caloric intake?

Using pandas and matplotlib, I sought out different ways of my data. I created a graph for each of my questions.

Here is a bar chart comparing the average caloric intake of every mood rating:

<img width="640" height="480" alt="q1" src="https://github.com/user-attachments/assets/20be047e-b992-4ab8-bf17-8f5acb8d6c00" />

I used a bar chart to compare the affects of my average calorie consumption.

My hypothesis was that my results would show that a lower mood would contribute to a higher caloric intake and that a higher my mood meant a more regular my caloric intake would be.
As you can see in the data, the former is shown to actually be the case. However, what I was not expecting was the dip displayed in the middle of the chart and the higher caloric intake after it. 

<img width="711" height="246" alt="Screenshot 2026-12-02 044857" src="https://github.com/user-attachments/assets/b2cc024c-97dc-46fe-a274-355aafb3f13e" />

This output shows that there was quite a negative weak correlation of -0.31 between mood and caloric consumption. The high standard deviation for 4 shows a lack of variability with inputs. On average, I consumed approximately 689 more calories when my mood was rated 1 compared to when it was rated 3.

I found quite a few limitations with this data:

* The number of entries for each category of mood were not evenly distributed. I had no caloric intake entries for 5 and only 2 for 1. In fact, 52% of my data has a mood rating of of 3. This makes the average for mood at 3 far more credible.
* Correlation does not define causation.
* Human error when collecting data.

Overall, the concluding implication is that I do consume more calories when I am in a lower mood, confirming my hypothesis. The limitations explained make me unable draw trustworthy conclusions about the relationship between mood and calories.

#### Question 2

Does my mood change based on activity level?

Originally, I thought that my mood might be higher on the days where I had a higher rate of activity. However, after reflecting upon the data, I am not surprised that this is not the case. Instead, I find it interesting that a moderate level of activity (30-60 mins) resulted in a higher mood of 3.33 than the high level of activity (60+mins) which resulted in a average mood rating of 2.76. My median mood entry was 3 and it is clear that mood has no strong positive relationship with activity. With a correlation coefficient of -0.30 my results imply that there might actually be a negative relationship. This suggests my mood lowers with increased activity.

<img width="598" height="164" alt="Screenshot 2026-12-02 154021" src="https://github.com/user-attachments/assets/85e4045c-9e9f-4825-85f4-800ea1070f72" />

Bar Chart:

<img width="640" height="480" alt="Figure_2" src="https://github.com/user-attachments/assets/46aa986e-38a6-4362-910d-516a01711bc0" />


Limitations:

* Human error
* My activity_mins feature only accounts for how many minutes I was active. It does not address what kind of activity I was carrying out.
* Correlation does not equal causation.
* My mood could possibly impact how much activity I got rather than vice versa.
* Unfair distribution of data for all categories. 66% of data was classified as high level activity time while only 9.5% was considered moderate level. Of course, a smaller sample size is far less trustworthy.

In conclusion, my chart shows moderate level of activity time to have the highest average mood rating but due to the small sample size and same median value across all categories, my hypothesis was not supported.

### Question 3

Is there a relationship between hours of sleep and weight?

My hypothesis for this question was that there would be a weak but positive relationship between the hours of sleep I obtained and my weight. In the end, I found no clear pattern between sleep duration and weight. The Pearson correlation of 0.12 implied a positive but weak linear relationship.

Scatter Plot:

<img width="640" height="480" alt="Figure_3" src="https://github.com/user-attachments/assets/428afeae-f9cc-4905-b56d-93f4d06d94ff" />

Limitations:

* The Pearson correlation coefficient of 0.14 indicates a very weak positive linear relationship between sleep duration and weight.
* Other features in my data and out of it will have impacted weight. Therefore making the relationship hard to monitor due to uncontrolled environment.
* Small sample (34 entries)
* Human error

I don't have much to say here as it is rather unsurprising. I feel that my limitations, especially the uncontrolled environment made it hard to find out if sleep duration had any significant impact on weight.

In conclusion, sleep duration alone is not a strong indicator of daily body weight. I will say my hypothesis was technically correct.

## Interface

I used Tkinter to create a functional interface for my data. I chose to use a GUI so I could make more design choices. This also allowed me to re-purpose the code I had previously utilised before. 

* Main Interface
* Scatter Plot Creation
* Grouped Analysis Function
* Data Input Interface that allows you to record new data from the application.

  
<img width="900" alt="Screenshot 2026-12-02 203601" src="https://github.com/user-attachments/assets/66064f2f-44f5-4de8-b17d-18d650aee8e3" />
<img width="900" alt="Screenshot 2026-12-02 203511" src="https://github.com/user-attachments/assets/77b533eb-6d16-48b2-afad-95c9db4179d4" />
<img width="900" alt="Screenshot 2026-12-02 203237" src="https://github.com/user-attachments/assets/682e407f-79ac-47e3-94f8-9474a80bbd2c" />
<img width="900" alt="Screenshot 2026-12-02 232610" src="https://github.com/user-attachments/assets/73a3ba75-e964-4b94-bc6a-c02c3ace5c9c" />



































