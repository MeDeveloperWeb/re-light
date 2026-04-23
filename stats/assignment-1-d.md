# Applied Statistics — Assignment

**Course Code:** STAT1IER601
**Subject:** Applied Statistics

---

## Q1. Explain the different methods of data collection in statistics.

### Introduction

In statistics, data collection is one of the most important steps because everything — analysis, interpretation, conclusions — depends on how good and accurate the collected data is. If the data itself is wrong or biased, then no matter how advanced the methods we use, the results will be misleading. Data can be broadly classified into two types based on how it is collected: **Primary Data** and **Secondary Data**.

### Primary Data

Primary data is the data which is collected fresh and for the first time by the investigator. This data has not been used or published anywhere before. It is original in nature and is collected directly from the source. Since the investigator himself collects this data, it is more reliable and relevant to the study being conducted.

The main methods of collecting primary data are:

**(i) Direct Personal Investigation:** In this method, the investigator personally goes to the respondents and collects the data by asking questions face to face. This method gives very accurate data because the investigator can cross-check the answers and clear any doubts on the spot. However, this method is very time-consuming and expensive, especially when the population is spread over a large area.

**(ii) Indirect Oral Investigation:** Sometimes the respondents are not willing to give information directly, or the topic is sensitive. In such cases, data is collected indirectly by interviewing other people who know about the subject. For example, if we want to know about the income of a person, we may ask their neighbours or colleagues. This method is useful but the accuracy depends on how well the third party knows the actual facts.

**(iii) By Filling Schedules:** In this method, the investigator goes to the respondents with a pre-designed schedule (a set of questions) and fills it in based on the responses. This is useful when the respondents are not educated enough to fill forms themselves.

**(iv) By Mailed Questionnaires:** Here, a well-structured questionnaire is sent to the respondents by post or email. They fill it and send it back. This method covers a large area at low cost but the response rate is usually low because many people ignore the questionnaire or don't return it.

**(v) Information from Local Agents and Correspondents:** In this method, agents or correspondents are appointed in different areas to collect data. They gather information from their locality and send it to the central office. Newspapers often use this method.

**(vi) By Old Records:** Sometimes data can be collected from existing records like registers, diaries, etc.

**(vii) By Direct Observational Method:** In this method, the investigator directly observes the phenomenon and records the data. This is commonly used in scientific experiments.

### Secondary Data

Secondary data is the data which has already been collected by someone else and has been published or used before. The investigator does not collect it fresh — instead, they use existing sources. Examples include government reports, census data, published research, statistical bulletins, etc.

Secondary data is of two types:
- **Published Sources:** Data available in government publications, journals, newspapers, reports of organisations like RBI, CSO, NSSO etc.
- **Unpublished Sources:** Data that has been collected by some agency but not yet published — like data maintained by private companies, trade unions, research scholars, etc.

### Difference between Primary and Secondary Data

The key difference is that primary data is original and collected first-hand, while secondary data is already available and has been collected by someone else. Primary data is more reliable but costly and time-consuming. Secondary data is cheaper and quicker to obtain but may not perfectly suit the purpose of the current study.

### Requisites of Reliable Data

For data to be reliable, it should be: (i) complete, (ii) consistent, (iii) accurate, and (iv) homogeneous in respect of the unit of information.

---

## Q2. Discuss the Measures of Central Tendency and Measures of Dispersion.

### Measures of Central Tendency

A measure of central tendency is a single value within the range of data which represents a group of individual values in a simple and concise manner so that the mind can get a quick understanding of the general size of the individuals in the group. Since the value lies within the range of data, it is known as a measure of central tendency.

The major classifications of averages are:
- **Mathematical averages:** Arithmetic mean, Geometric mean, Harmonic mean
- **Positional averages:** Median, Mode, Quartiles, Deciles, Percentiles
- **Commercial averages:** Moving average, Progressive average, Composite average

#### (a) Arithmetic Mean (A.M.)

Arithmetic mean is the most commonly used average. It is defined as the sum of all values divided by the total number of values.

**Formula:** A.M. = Σxi / N, for i = 1, 2, 3, ..., N

**Merits of Arithmetic Mean:**
- It is easy to calculate and simple to understand
- It is rigidly defined — there is no ambiguity
- It is based on all observations
- Observations are not required to be arranged in order
- It provides a sound basis for comparison of two or more series
- It can be calculated if partial calculations are available
- It is less susceptible to sampling fluctuations
- Most suitable for further algebraic treatment

**Demerits of Arithmetic Mean:**
- It is too much affected by extreme values
- It mostly does not correspond to any actual value in the set of observations
- It cannot be calculated for frequency distribution with open-end classes
- It does not convey any information about the spread or trend of data
- It is not a suitable measure of central value in case of highly skewed distribution

#### (b) Median

Median is the value of the middle item when the data is arranged in ascending or descending order. It divides the data into two equal halves — 50 per cent of the values are to the left and 50 per cent are to the right of the median.

For ungrouped data: First arrange data in order. If N is odd, median is the value of (N+1)/2 th item. If N is even, median is the average of N/2 th and (N/2 + 1) th items.

**For grouped data:**
Median = L₀ + ((N/2 - c) / f) × l

Where L₀ = lower limit of median class, N = total frequency, c = cumulative frequency just above the median class, f = frequency of median class, l = class interval.

**Merits:** Not affected by extreme values, can be calculated for open-end classes, can be located even for qualitative data, and can be determined graphically.

**Demerits:** Not based on all observations, not suitable for further algebraic treatment, affected more by sampling fluctuations than mean.

#### (c) Mode

Mode is the value which occurs most frequently in a set of data. It is the most typical or fashionable value.

**For grouped data:**
Mode = L₀ + (Δ₁ / (Δ₁ + Δ₂)) × l

Where L₀ = lower limit of modal class, Δ₁ = difference of modal frequency from preceding class frequency, Δ₂ = difference of modal frequency from following class frequency, l = class interval.

#### (d) Geometric Mean (G.M.)

Geometric mean is the Nth root of the product of N values. It is most suitable for averaging ratios, rates of change, and index numbers.

**Formula:** G.M. = (x₁ × x₂ × ... × xₙ)^(1/n)

#### (e) Harmonic Mean (H.M.)

Harmonic mean is the inverse of the arithmetic mean of the reciprocals of the observations in a set.

**Formula:** H.M. = N / Σ(1/xi)

Harmonic mean is suitable when values are pertaining to rate of change per unit time, like speed, number of items produced per day, etc.

**Important Relationship:** A.M. ≥ G.M. ≥ H.M.

### Measures of Dispersion

While central tendency gives us the central value, it does not tell anything about how spread out the data is. Two datasets can have the same mean but very different spread. Measures of dispersion tell us how much the observations vary from the central value.

#### (a) Range

Range is the simplest measure of dispersion. It is the difference between the largest and smallest values in the data.

**Range = Largest value – Smallest value**

It is easy to calculate but is affected by extreme values and does not consider intermediate values.

#### (b) Mean Deviation

Mean deviation is the arithmetic mean of the absolute deviations of all values from a central value (usually mean or median).

**Formula:** M.D. = Σ|xi - x̄| / N

Mean deviation considers all observations and is simple to understand, but the use of absolute values makes it unsuitable for further mathematical treatment.

#### (c) Standard Deviation (S.D.)

Standard deviation is the most widely used and most important measure of dispersion. It is the square root of the arithmetic mean of the squares of deviations from the mean.

**Formula:** σ = √(Σ(xi - x̄)² / N)

The square of standard deviation is called **Variance** (σ²).

**Merits of Standard Deviation:**
- It is rigidly defined and based on all observations
- It is suitable for further algebraic treatment
- It is less affected by fluctuations of sampling
- It is used in many advanced statistical techniques like correlation, regression, and testing of hypotheses

#### (d) Quartile Deviation

Quartile deviation is half of the difference between the third quartile (Q₃) and the first quartile (Q₁).

**Q.D. = (Q₃ - Q₁) / 2**

It is also called semi-interquartile range. It is useful when we want to measure the spread of the middle 50% of the data.

---

## Q3. Describe the steps involved in planning of a survey.

### Introduction

Survey research is one of the most common methods of collecting primary data. A survey involves collecting information from a sample of individuals through their responses to questions. But before conducting a survey, proper planning is essential. Without proper planning, the survey results may be biased, unreliable, or completely useless. The planning of a survey involves several systematic steps.

### Steps Involved in Planning of a Survey

#### Step 1: Define the Objective of the Survey

The very first step is to clearly define what we want to find out. A clear-cut objective of the survey should be spelled out. Without a clear objective, the survey will lose direction and collect irrelevant data. For example, if the survey is about road safety, we need to decide whether we want to study two-wheeler drivers, four-wheeler drivers, pedestrians, or all of them.

#### Step 2: Define the Population

The population is the entire group of subjects the researcher wants information on. In research, population means a clearly defined group of entities that have some characteristics in common. The population for the survey must be clearly defined — who exactly will be studied? This is important because the wrong population will give wrong results.

#### Step 3: Decide between Sample Survey and Census

After defining the population, we need to decide whether to conduct a census (study every member of the population) or a sample survey (study only a selected part). Census gives complete information but is expensive, time-consuming, and sometimes impossible. Sample surveys are economical, quick, and if planned properly, can give very precise information. Usually census is used when population is small, and sample survey when population is large.

#### Step 4: Determine the Scope of the Survey

Different aspects to be covered to achieve the fixed objectives should be clearly explained. The scope defines what variables will be measured, what questions will be asked, and what geographic area will be covered.

#### Step 5: Define the Terms

All the terms involved in a survey should be defined without ambiguity so that no unit is likely to fall in more than one category. Clear definitions prevent confusion during data collection.

#### Step 6: State the Hypothesis

The hypothesis to be tested should be stated. The hypothesis is the assumption or claim that we want to verify through the data collected by the survey. The data collection method should be laid down in accordance with the objectives of the survey.

#### Step 7: Select the Sampling Method

If a sample survey is chosen, the next step is to select the appropriate sampling method. There are two broad categories:

**Probability Sampling Methods:**
- *Simple Random Sampling:* Every individual has an equal chance of being selected. Done through lottery method or random number tables.
- *Systematic Random Sampling:* A skip interval (K = N/n) is calculated and every Kth element is selected after a random start.
- *Stratified Random Sampling:* Population is divided into homogeneous subgroups (strata) and samples are drawn from each stratum. This ensures all important subgroups are represented.
- *Cluster Sampling:* Population is divided into natural clusters (like villages, schools), and entire clusters are randomly selected.

**Non-Probability Sampling Methods:**
- *Convenience Sampling:* Subjects are selected based on easy availability.
- *Judgement Sampling:* Researcher selects subjects based on their knowledge and judgement.
- *Quota Sampling:* Population is divided into categories and a fixed number is selected from each.
- *Snowball Sampling:* Existing respondents refer new respondents, creating a chain.

#### Step 8: Determine the Sample Size

The sample size should be large enough to give reliable results but not so large that it becomes impractical. The sample size can be determined using statistical formulas or published tables. The formula considers the desired confidence level, margin of error, and population variability.

#### Step 9: Design the Questionnaire or Schedule

A good questionnaire should have these characteristics:
- It should extract all information required for the report
- Each question should have almost all alternative answers
- Questions should be clear and without any ambiguity
- Questions should be mutually exclusive in nature
- Very personal questions should be avoided
- The questionnaire should not be very lengthy and time-consuming

#### Step 10: Collect and Process the Data

After all the planning, the actual data collection takes place. The collected data is then processed — which includes editing (checking for errors), coding (assigning numerical values), tabulation (arranging in tables), and analysis (applying statistical methods).

### Precautions to Ensure Reliable Data

Following precautions should be taken during planning:
- Data should be complete, consistent, accurate, and homogeneous
- Sources of data should be reliable
- Errors in data collection (both sampling and non-sampling errors) should be minimised
- Sampling errors arise when the sample is not representative of the population
- Non-sampling errors arise due to incorrect responses, data entry mistakes, coding errors, unclear population definition, etc.

### Conclusion

A well-planned survey is the foundation of good statistical analysis. Each step — from defining the objective to processing the data — requires careful thought and execution. Skipping any step or doing it carelessly can lead to biased results that do not reflect reality.

---
