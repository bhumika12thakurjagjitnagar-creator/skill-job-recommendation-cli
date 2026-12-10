JOBS = [
    {
        "title": "Junior Backend Developer",
        "skills": ["python", "sql", "fastapi", "git"],
    },
    {"title": "Data Analyst Intern", "skills": ["python", "sql", "excel"]},
    {
        "title": "AI / ML Intern",
        "skills": ["python", "pandas", "numpy", "machine learning"],
    },
    {"title": "Junior Data Engineer", "skills": ["python", "sql", "etl", "git"]},
]


def get_user_skills():
  raw_input = input(
      "Apni skills comma se alag karke likho (e.g. python, sql, git): "
  )
  return [skill.strip().lower() for skill in raw_input.split(",") if skill.strip()]


def evaluate_jobs(user_skills, jobs):
  results = []

  for job in jobs:
    matched = [skill for skill in job["skills"] if skill in user_skills]
    missing = [skill for skill in job["skills"] if skill not in user_skills]
    match_percent = round((len(matched) / len(job["skills"])) * 100, 1)

    results.append({
        "title": job["title"],
        "matched": matched,
        "missing": missing,
        "match_percent": match_percent,
    })

  return sorted(results, key=lambda x: x["match_percent"], reverse=True)


def display_recommendations(ranked_jobs):
  print("\n--- Ranked Job Recommendations ---")
  for rank, item in enumerate(ranked_jobs, start=1):
    print(f"Rank {rank}: {item['title']} ({item['match_percent']} %)")
    print("  Matched:", item["matched"])
    print("  Missing:", item["missing"])

  top_job = ranked_jobs[0]
  print(
      "\nBest Match:",
      top_job["title"],
      "with",
      top_job["match_percent"],
      "%",
  )

  if top_job["missing"]:
    print("Suggested Next Skill to Learn:", top_job["missing"][0])
  else:
    print("Great! Tumhare paas is role ki saari listed skills hain.")


def main():
  user_skills = get_user_skills()
  ranked_jobs = evaluate_jobs(user_skills, JOBS)
  display_recommendations(ranked_jobs)


if __name__ == "__main__":
  main()