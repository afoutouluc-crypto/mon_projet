"""
Point d'entree execute par le planificateur (cron/Task Scheduler).
"""
from src.metier.orchestrateur import executer_cycle_quotidien

if __name__ == "__main__":
    executer_cycle_quotidien()