# RosPug Quadruped

I trained a quadruped in simulation and checked how the model’s joints mapped to the physical servos.

**Joint calibration example** · Python · CSV

[Project gallery](https://anu-kumarakurup-robotics.mortyyy.chatgpt.site/#project-ros) · [Project brief (PDF)](https://anu-kumarakurup-robotics.mortyyy.chatgpt.site/files/rospug-quadruped.pdf)

<img src="preview.jpg" width="640" alt="RosPug hardware">

Run `python check_joints.py` after extracting the folder. The script uses Python 3.9 or later and the standard library. It has no robot connection.

## Project context

The NYU team trained a locomotion policy in Isaac Lab. Transferring the policy to the physical quadruped exposed a mismatch between the servo zero points and the reference angles used during training. The project also documented a joint ordering constraint. The policy grouped the hips together, followed by the thighs and then the shins.

## What this example shows

This is a new offline reconstruction of the calibration problem. All CSV numbers, direction signs and the leg order within each group are illustrative. They are unsuitable for commanding a robot. The package does not include the original training code, hardware calibration values or learned policy.

The CSV starts in leg order. FL and FR denote front left and front right. RL and RR denote rear left and rear right. The script looks up each joint by name, then emits the joint groups in policy order.

For each joint, the reference pose supplies the measured encoder reading and the known model angle in degrees. With a known direction sign, the calibration is

    offset = reference_deg - sign * zero_reading_deg
    mapped = sign * test_reading_deg + offset

A second pose provides an independent check against `expected_deg`. The script prints the mapped angle in radians, the signed error in degrees, and the root mean square error before and after correction.

Try reversing the order of the CSV data rows. The policy vector should stay the same. Then change a single test reading by five degrees and inspect its effect on the reported errors.
