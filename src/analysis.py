import pandas as pd
import matplotlib.pyplot as plt
from src.db import get_connection

conn = get_connection()

query_login_count = """
SELECT u.Username, COUNT(*) AS LoginCount
FROM Logs l
JOIN Users u ON l.UserID = u.UserID
WHERE l.ActionType = 'LOGIN'
GROUP BY u.Username
"""

df_login = pd.read_sql(query_login_count, conn)
print("\n--- Login Count by User ---")
print(df_login)

plt.figure()
plt.bar(df_login["Username"], df_login["LoginCount"])
plt.title("Login Count by User")
plt.xlabel("User")
plt.ylabel("Login Count")
plt.tight_layout()
plt.savefig("report/login_count.png")
plt.close()

query_failed = """
SELECT u.Username, COUNT(*) AS FailedCount
FROM Logs l
JOIN Users u ON l.UserID = u.UserID
WHERE l.Status = 'FAILED'
GROUP BY u.Username
"""

df_failed = pd.read_sql(query_failed, conn)
print("\n--- Failed Logins ---")
print(df_failed)

plt.figure()
plt.bar(df_failed["Username"], df_failed["FailedCount"])
plt.title("Failed Logins by User")
plt.xlabel("User")
plt.ylabel("Failed Attempts")
plt.tight_layout()
plt.savefig("report/failed_logins.png")
plt.close()

query_sessions = """
SELECT 
    u.Username,
    DATEDIFF(MINUTE, s.LoginTime, s.LogoutTime) AS SessionMinutes
FROM Sessions s
JOIN Users u ON s.UserID = u.UserID
WHERE s.LogoutTime IS NOT NULL
"""

df_sessions = pd.read_sql(query_sessions, conn)
print("\n--- Session Durations ---")
print(df_sessions)

plt.figure()
plt.bar(df_sessions["Username"], df_sessions["SessionMinutes"])
plt.title("Session Duration (Minutes)")
plt.xlabel("User")
plt.ylabel("Minutes")
plt.tight_layout()
plt.savefig("report/session_duration.png")
plt.close()

conn.close()
print("\n✅ Analysis completed. Charts saved in /report folder.")
