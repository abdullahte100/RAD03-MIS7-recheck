; benchmark generated from python API
(set-info :status unknown)
(declare-fun e () Int)
(declare-fun c () Int)
(declare-fun f () Int)
(assert
 (>= e 0))
(assert
 (>= c 0))
(assert
 (= f (- 41 (* 2 e))))
(assert
 (>= f 20))
(assert
 (<= (+ f c) 22))
(assert
 (not (and (= f 21) (= e 10) (<= c 1))))
(check-sat)
