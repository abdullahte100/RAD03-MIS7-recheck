; benchmark generated from python API
(set-info :status unknown)
(declare-fun e () Int)
(declare-fun f () Int)
(assert
 (>= e 0))
(assert
 (= f (- 40 (* 2 e))))
(assert
 (>= f 19))
(assert
 (< f 20))
(check-sat)
