from telemetry_source import *
from diagnostics import *

print("Student:", LAST_NAME, STUDENT_ID)
print("Seed Number:", SEED_NUM)
print("Favorite Artist:", FAVORITE_ARTIST)
print("Stream Length:", STREAM_LENGTH)
print("Generated Telemetry Data:", list(telemetry_stream()))

results = process_stream(telemetry_stream())
report = build_report(results)

print("--- RECURSIVE ANALYSIS ---")
for volts, depth in report["abnormal"]:
    print(f"Abnormal {volts} V -> normalized after {depth} recursive call(s)")

print("--- EXECUTION LOG ---")
for line in process_log:
    print(line)

print("--- FINAL DIAGNOSTIC SUMMARY ---")
print("Processed Readings:", report["processed"])
print("Valid Readings:", report["valid"])
print("Invalid Readings:", report["invalid"])
print("Abnormal Conditions:", len(report["abnormal"]))
print("Overall Equipment Status:", report["status"])