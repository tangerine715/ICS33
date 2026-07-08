import random
def create_test_cases() -> list[tuple[str,str,str]]:
    """Creates test cases for testing project1 (device propagation), returned as a
    list of 3-parameter tuples with the test name, input text, and expected
    output text."""

    inp1 = '''
            LENGTH 45
            DEVICE 1
            DEVICE 2
            PROPAGATE 1 2 10
            PROPAGATE 2 1 20
    
            ALERT 1 OhNo 0   
            '''

    out1 = '''
            @0: #1 SENT ALERT TO #2: OhNo
            @10: #2 RECEIVED ALERT FROM #1: OhNo
            @10: #2 SENT ALERT TO #1: OhNo
            @30: #1 RECEIVED ALERT FROM #2: OhNo
            @30: #1 SENT ALERT TO #2: OhNo
            @40: #2 RECEIVED ALERT FROM #1: OhNo
            @40: #2 SENT ALERT TO #1: OhNo
            @45: END
            '''

    inp3 = '''
            LENGTH 50
            DEVICE 1
            DEVICE 2
            PROPAGATE 1 2 10
            PROPAGATE 2 1 20
    
            ALERT 1 OhNo 0  
            '''

    out3 = '''
            @0: #1 SENT ALERT TO #2: OhNo
            @10: #2 RECEIVED ALERT FROM #1: OhNo
            @10: #2 SENT ALERT TO #1: OhNo
            @30: #1 RECEIVED ALERT FROM #2: OhNo
            @30: #1 SENT ALERT TO #2: OhNo
            @40: #2 RECEIVED ALERT FROM #1: OhNo
            @40: #2 SENT ALERT TO #1: OhNo
            @50: END
            '''

    inp4 = '''
            # sample comment
            LENGTH 45
            DEVICE 1
            DEVICE 2
            PROPAGATE 1 2 10
            PROPAGATE 2 1 20
    
            ALERT 1 OhNo 0   
            '''

    out4 = '''
            @0: #1 SENT ALERT TO #2: OhNo
            @10: #2 RECEIVED ALERT FROM #1: OhNo
            @10: #2 SENT ALERT TO #1: OhNo
            @30: #1 RECEIVED ALERT FROM #2: OhNo
            @30: #1 SENT ALERT TO #2: OhNo
            @40: #2 RECEIVED ALERT FROM #1: OhNo
            @40: #2 SENT ALERT TO #1: OhNo
            @45: END
            '''

    inp5 = '''
            LENGTH 60
            DEVICE 1
            DEVICE 2
            PROPAGATE 1 2 10
            PROPAGATE 2 1 20

            ALERT 1 OhNo 0  
            CANCEL 1 OhNo 25 
            '''

    out5 = '''
            @0: #1 SENT ALERT TO #2: OhNo
            @10: #2 RECEIVED ALERT FROM #1: OhNo
            @10: #2 SENT ALERT TO #1: OhNo
            @25: #1 SENT CANCELLATION TO #2: OhNo
            @30: #1 RECEIVED ALERT FROM #2: OhNo
            @35: #2 RECEIVED CANCELLATION FROM #1: OhNo
            @35: #2 SENT CANCELLATION TO #1: OhNo
            @55: #1 RECEIVED CANCELLATION FROM #2: OhNo
            @60: END
            '''

    inp6 = '''
            LENGTH 60
            DEVICE 1
            DEVICE 2
            PROPAGATE 1 2 10
            PROPAGATE 2 1 20

            ALERT 1 OhNo 0  
            CANCEL 1 OhNo 30
            '''

    out6 = '''
            @0: #1 SENT ALERT TO #2: OhNo
            @10: #2 RECEIVED ALERT FROM #1: OhNo
            @10: #2 SENT ALERT TO #1: OhNo
            @30: #1 RECEIVED ALERT FROM #2: OhNo
            @30: #1 SENT ALERT TO #2: OhNo
            @30: #1 SENT CANCELLATION TO #2: OhNo
            @40: #2 RECEIVED ALERT FROM #1: OhNo
            @40: #2 SENT ALERT TO #1: OhNo
            @40: #2 RECEIVED CANCELLATION FROM #1: OhNo
            @40: #2 SENT CANCELLATION TO #1: OhNo
            @60: END
            '''

    inp7 = '''
            LENGTH 60
            DEVICE 1
            DEVICE 2
            PROPAGATE 1 2 10
            PROPAGATE 2 1 20

            ALERT 1 OhNo 0  
            CANCEL 1 OhNo 30
            '''
    imp7li = inp7.split('\n')
    random.seed(100)
    random.shuffle(imp7li)

    inp7 = ''.join(item + '\n' for item in imp7li)

    out7 = '''
            @0: #1 SENT ALERT TO #2: OhNo
            @10: #2 RECEIVED ALERT FROM #1: OhNo
            @10: #2 SENT ALERT TO #1: OhNo
            @30: #1 RECEIVED ALERT FROM #2: OhNo
            @30: #1 SENT ALERT TO #2: OhNo
            @30: #1 SENT CANCELLATION TO #2: OhNo
            @40: #2 RECEIVED ALERT FROM #1: OhNo
            @40: #2 SENT ALERT TO #1: OhNo
            @40: #2 RECEIVED CANCELLATION FROM #1: OhNo
            @40: #2 SENT CANCELLATION TO #1: OhNo
            @60: END
            '''

    inp8 = '''
            LENGTH 60
            DEVICE 1
            DEVICE 2
            DEVICE 3
            PROPAGATE 1 2 10
            PROPAGATE 1 3 20
            PROPAGATE 2 1 30

            ALERT 1 OhNo 0  
            CANCEL 1 OhNo 30
            '''

    out8 = '''
            @0: #1 SENT ALERT TO #2: OhNo
            @0: #1 SENT ALERT TO #3: OhNo
            @10: #2 RECEIVED ALERT FROM #1: OhNo
            @10: #2 SENT ALERT TO #1: OhNo
            @20: #3 RECEIVED ALERT FROM #1: OhNo
            @30: #1 SENT CANCELLATION TO #2: OhNo
            @30: #1 SENT CANCELLATION TO #3: OhNo
            @40: #1 RECEIVED ALERT FROM #2: OhNo
            @40: #2 RECEIVED CANCELLATION FROM #1: OhNo
            @40: #2 SENT CANCELLATION TO #1: OhNo
            @50: #3 RECEIVED CANCELLATION FROM #1: OhNo
            @60: END
            '''

    inp2 = '''
            # sample_input.txt
            #
            # ICS 33 Winter 2025
            # Project 1: Calling All Stations
            #
            # This is a sample input file that matches the example scenario described
            # in the section of the project write-up titled "The simulation model".
        
            # The simulation's length is high enough that every event occurring in the
            # example will occur before the simulation ends.
            LENGTH 9999
        
        
            # These are the four devices from that example
            DEVICE 1
            DEVICE 2
            DEVICE 3
            DEVICE 4
        
        
            # These are the propagation rules described in that example
            PROPAGATE 1 2 750
            PROPAGATE 2 3 1250
            PROPAGATE 3 4 500
            PROPAGATE 4 1 1000
        
        
            # Here, we have the one scheduled alert and its subsequent cancellation
            # described in that example
            ALERT 1 Trouble 0
            CANCEL 1 Trouble 2200     
            '''

    out2 = '''
            @0: #1 SENT ALERT TO #2: Trouble
            @750: #2 RECEIVED ALERT FROM #1: Trouble
            @750: #2 SENT ALERT TO #3: Trouble
            @2000: #3 RECEIVED ALERT FROM #2: Trouble
            @2000: #3 SENT ALERT TO #4: Trouble
            @2200: #1 SENT CANCELLATION TO #2: Trouble
            @2500: #4 RECEIVED ALERT FROM #3: Trouble
            @2500: #4 SENT ALERT TO #1: Trouble
            @2950: #2 RECEIVED CANCELLATION FROM #1: Trouble
            @2950: #2 SENT CANCELLATION TO #3: Trouble
            @3500: #1 RECEIVED ALERT FROM #4: Trouble
            @4200: #3 RECEIVED CANCELLATION FROM #2: Trouble
            @4200: #3 SENT CANCELLATION TO #4: Trouble
            @4700: #4 RECEIVED CANCELLATION FROM #3: Trouble
            @4700: #4 SENT CANCELLATION TO #1: Trouble
            @5700: #1 RECEIVED CANCELLATION FROM #4: Trouble
            @9999: END
            '''

    inp9 = '''
                LENGTH 45
                DEVICE 1
                DEVICE 2
                PROPAGATE 1 2 10
                PROPAGATE 2 1 20

                CANCEL 1 OhNo 0   
                '''

    out9 = '''
                @0: #1 SENT CANCELLATION TO #2: OhNo
                @10: #2 RECEIVED CANCELLATION FROM #1: OhNo
                @10: #2 SENT CANCELLATION TO #1: OhNo
                @30: #1 RECEIVED CANCELLATION FROM #2: OhNo
                @30: #1 SENT CANCELLATION TO #2: OhNo
                @40: #2 RECEIVED CANCELLATION FROM #1: OhNo
                @40: #2 SENT CANCELLATION TO #1: OhNo
                @45: END
                '''

    param_list = [
                    ('test_simple_alert_loop_two_devices',inp1,out1),
                    ('test_nothing_else_happens_at_end_including_sent_alerts', inp3, out3),
                    ('test_comment_skipped_in_simple_loop', inp4, out4),
                    ('test_simple_cancellation', inp5, out5),
                    ('test_same_time_alert_and_cancellation_has_alert_first', inp6, out6),
                    ('test_randomized_order_produces_the_same_output', inp7, out7),
                    ('test_propagation_to_multiple_devices_from_same_device', inp8, out8),
                    ('test_can_take_cancellation_with_no_prior_alert', inp9, out9),
                    ('test_fully_given_case',inp2,out2)
                 ]

    return param_list