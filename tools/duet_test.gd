extends Node
func _ready() -> void:
	var fails := []
	if not is_equal_approx(DuetJudge.BPM, 252.0):
		fails.append("bpm=%s" % str(DuetJudge.BPM))
	var j := DuetJudge.new()
	add_child(j)
	var b := DuetJudge.BEAT
	# 第 1 轮（3 音，时值 1,2,2）：正确节奏
	j._round = 0
	j._onsets = [0.0, b, b + 2.0 * b]
	j._durations = [0.0, 0.0, 2.0 * b]
	if not j._judge(3):
		fails.append("r1_perfect")
	# 第 1 轮：故意拖慢 → 应失败
	j._onsets = [0.0, b * 1.6, b * 1.6 + 3.5 * b]
	j._durations = [0.0, 0.0, 0.5 * b]
	if j._judge(3):
		fails.append("r1_bad_should_fail")
	# 第 3 轮（11 音）：正确 9/11 应通过（构造 10 IOI + 尾音全对）
	j._round = 2
	var ons := [0.0]
	var cum := 0.0
	for i in range(10):
		cum += float(DuetJudge.DURATIONS[i]) * b
		ons.append(cum)
	j._onsets = ons
	j._durations = []
	for _i in range(10):
		j._durations.append(0.0)
	j._durations.append(float(DuetJudge.DURATIONS[10]) * b)
	if not j._judge(11):
		fails.append("r3_perfect")
	print("DUET OK" if fails.is_empty() else "DUET FAIL:" + str(fails))
	get_tree().quit(0 if fails.is_empty() else 1)
