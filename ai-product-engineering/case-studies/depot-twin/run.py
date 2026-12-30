"""Run all six experiments and the production review with Python 3.10+ and the standard library."""
import step1_build
import step2_break
import step3_measure
import step4_improve
import step5_decide
import step6_monitor
import review

if __name__ == '__main__':
    for step in (step1_build, step2_break, step3_measure, step4_improve, step5_decide, step6_monitor, review):
        step.main()
        print()
