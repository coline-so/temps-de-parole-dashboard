import streamlit as st

def render():
    st.header("Conclusions")
    st.success("""
Across more than a million hours of French radio and television programs, this analysis paints a consistent picture:  
**women remain significantly underrepresented in speaking time**, despite measurable progress over the past two decades.

- **Long-term evolution:** Since the mid-1990s, women’s speaking time has gradually increased, rising from roughly one-quarter to around one-third of total airtime.  
  This steady progression reflects growing awareness and regulatory efforts toward gender equality, but parity is still distant.  

- **Public vs. private broadcasters:** Public channels show a **slight but persistent advantage**, likely due to institutional commitments to diversity.  
  However, the gap rarely exceeds a few percentage points, indicating that structural biases persist across the entire audiovisual sector.  

- **Daily patterns:** Women speak **more during daytime slots** (especially around noon and early afternoon) but are **less visible during prime time**,  
  when audiences are largest and programs most influential.  

- **Weekly rhythm:** Representation stays stable across weekdays, with a mild decline over the weekend — echoing the prevalence of sports and commentary, traditionally male domains.  

- **By channel and genre:** Strong disparities exist between stations.  
  **Music and entertainment channels** (e.g., Chérie FM, M6) approach parity, whereas **news and political networks** (France 3, CNews) remain far behind, revealing that **content type** matters more than ownership or medium.

> **In summary:** French broadcast media have moved toward better balance, but progress remains uneven and fragile.  
> Achieving full parity requires continued structural change — not only in who speaks, but also **in who decides what gets said, when, and by whom**.
""")

    st.info("Areas for improvement: 1) cross-reference WST% with vacations/holidays, 2) filter by time slot (bonus, morning), 3) export CSV/PNG., 4)compare with recent ARCOM reports and incorporate program categories (news, sports, etc.).")
