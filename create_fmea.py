import pandas as pd

def create_fmea_data():
    print("Generating Automotive Risk Data...")

    # THE FMEA DATA MODEL
    # We are modeling an "Airbag Deployment System"
    data = [
        {
            "Process_Step": "Sensor Signal",
            "Failure_Mode": "Corrosion on connector pins",
            "Effect_of_Failure": "Airbag fails to deploy in crash",
            "Severity (1-10)": 10,  # 10 = Death/Injury
            "Potential_Cause": "Moisture seal failure",
            "Occurrence (1-10)": 4, # Happens occasionally
            "Current_Control": "Visual Inspection",
            "Detection (1-10)": 6   # Hard to see visually
        },
        {
            "Process_Step": "Control Module",
            "Failure_Mode": "Software Logic Freeze",
            "Effect_of_Failure": "Inadvertent deployment (Explodes randomly)",
            "Severity (1-10)": 9,
            "Potential_Cause": "Memory buffer overflow",
            "Occurrence (1-10)": 2,
            "Current_Control": "Software Simulation",
            "Detection (1-10)": 3   # Software tests usually catch this
        },
        {
            "Process_Step": "Gas Inflator",
            "Failure_Mode": "Propellant Degradation",
            "Effect_of_Failure": "Metal shrapnel ejected",
            "Severity (1-10)": 10,
            "Potential_Cause": "High humidity exposure",
            "Occurrence (1-10)": 5,
            "Current_Control": "Lot Acceptance Testing",
            "Detection (1-10)": 5
        },
        {
            "Process_Step": "Dashboard Cover",
            "Failure_Mode": "Plastic cover too thick",
            "Effect_of_Failure": "Airbag trapped behind dash",
            "Severity (1-10)": 7,
            "Potential_Cause": "Molding injection error",
            "Occurrence (1-10)": 3,
            "Current_Control": "Laser measurement",
            "Detection (1-10)": 2   # Easy to detect
        }
    ]

    df = pd.DataFrame(data)
    df.to_csv('airbag_fmea_data.csv', index=False)
    print("Success! 'airbag_fmea_data.csv' created.")

if __name__ == "__main__":
    create_fmea_data()