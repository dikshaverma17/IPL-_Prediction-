import streamlit as st
import pickle
import pandas as pd
import sklearn

st.title("INDIAN PREMIRE LEAGUE (IPL) WIN-PREDICTION")
st.write("This is a simple web application that predicts the winner of an IPL match based on the teams playing and the venue. The prediction is made using a machine learning model trained on historical IPL data.")
pipe = pickle.load(open("pipe1.pkl", "rb"))
st.header("The users are requested to fill the following details to get the prediction:")
col1, col2 = st.columns(2)
with col1:
    team1 = st.selectbox("Select Batting Team", ["Mumbai Indians", "Chennai Super Kings", "Royal Challengers Bangalore", "Kolkata Knight Riders", "Delhi Daredevils", "Rajasthan Royals", "Sunrisers Hyderabad", "Gujarat Lions"])
with col2:
    team2 = st.selectbox("Select Bowling Team", ["Mumbai Indians", "Chennai Super Kings", "Royal Challengers Bangalore", "Kolkata Knight Riders", "Delhi Daredevils", "Rajasthan Royals", "Sunrisers Hyderabad", "Gujarat Lions"])
cricket_stadium = ['MA Chidambaram Stadium, Chepauk, Chennai',
       'Rajiv Gandhi International Stadium, Uppal', 'Wankhede Stadium',
       'Maharashtra Cricket Association Stadium', 'Eden Gardens',
       'Wankhede Stadium, Mumbai', 'Zayed Cricket Stadium, Abu Dhabi',
       'Newlands', 'MA Chidambaram Stadium, Chepauk', 'Brabourne Stadium',
       'Narendra Modi Stadium, Ahmedabad',
       'Punjab Cricket Association Stadium, Mohali', 'Feroz Shah Kotla',
       'Punjab Cricket Association IS Bindra Stadium, Mohali',
       'M.Chinnaswamy Stadium', 'Kingsmead',
       'Sawai Mansingh Stadium, Jaipur',
       'Dubai International Cricket Stadium',
       'M Chinnaswamy Stadium, Bengaluru', 'Sawai Mansingh Stadium',
       'M Chinnaswamy Stadium', 'Brabourne Stadium, Mumbai',
       'Dr DY Patil Sports Academy, Mumbai', 'Dr DY Patil Sports Academy',
       'SuperSport Park', 'Holkar Cricket Stadium',
       'Eden Gardens, Kolkata', 'Sheikh Zayed Stadium',
       'Bharat Ratna Shri Atal Bihari Vajpayee Ekana Cricket Stadium, Lucknow',
       'Sardar Patel Stadium, Motera',
       'Maharashtra Cricket Association Stadium, Pune',
       'Sharjah Cricket Stadium', 'Arun Jaitley Stadium, Delhi',
       'New Wanderers Stadium', "St George's Park",
       'Barsapara Cricket Stadium, Guwahati',
       'Shaheed Veer Narayan Singh International Stadium',
       'Barabati Stadium',
       'Dr. Y.S. Rajasekhara Reddy ACA-VDCA Cricket Stadium, Visakhapatnam',
       'Dr. Y.S. Rajasekhara Reddy ACA-VDCA Cricket Stadium',
       'Vidarbha Cricket Association Stadium, Jamtha',
       'Arun Jaitley Stadium',
       'Rajiv Gandhi International Stadium, Uppal, Hyderabad',
       'Punjab Cricket Association IS Bindra Stadium, Mohali, Chandigarh',
       'MA Chidambaram Stadium',
       'Himachal Pradesh Cricket Association Stadium',
       'Rajiv Gandhi International Stadium', 'OUTsurance Oval',
       'JSCA International Stadium Complex', 'De Beers Diamond Oval',
       'Punjab Cricket Association IS Bindra Stadium',
       'Maharaja Yadavindra Singh International Cricket Stadium, Mullanpur',
       'Buffalo Park',
       'Maharaja Yadavindra Singh International Cricket Stadium, New Chandigarh',
       'Himachal Pradesh Cricket Association Stadium, Dharamsala',
       'Subrata Roy Sahara Stadium']
venue = st.selectbox("Select Venue", sorted(cricket_stadium))

target = st.number_input("Target Score", min_value=0, max_value=400)
  
col3, col4, col5 = st.columns(3)
with col3:
    score = st.number_input("Current Score")
with col4:
    overs = st.number_input("Overs Completed") 
with col5:
    wickets = st.number_input("Wickets Fallen")
if st.button("Predict Winner"):
    runs_left = target - score
    balls_left = 120 - (int(overs) * 6 + int((overs - int(overs)) * 10))
    wickets_left = 10 - wickets
    crr = score / overs if overs > 0 else 0
    rrr = ((runs_left * 6) / balls_left )if balls_left > 0 else 0
    input_df = pd.DataFrame({
        'batting_team': [team1],
        'bowling_team': [team2],
        'venue': [venue],
        'runs_left': [runs_left],
        'ball_left': [balls_left],
        'wickets_left': [wickets_left],
        'total_runs': [target],
        'current_run_rate': [crr],
        'required_run_rate': [rrr]
    })
    result = pipe.predict_proba(input_df)
    st.header(f"{team1} has {result[0][1]*100:.2f}% chances of winning the match")