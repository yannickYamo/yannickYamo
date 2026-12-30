"""Run all six Receipts experiments offline."""
import step1_build
import step2_break
import step3_measure
import step4_improve
import step5_decide
import step6_monitor

if __name__ == '__main__':
    for lesson in (step1_build, step2_break, step3_measure, step4_improve,
                   step5_decide, step6_monitor):
        lesson.main()
        print()
