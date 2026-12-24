# pypurs: raw
def unfoldr1ArrayImpl(isNothing):
    def _g1(fromJust):
        def _g2(fst):
            def _g3(snd):
                def _g4(f):
                    def _g5(b):
                        result = []
                        value = b
                        while True:
                            tup = f(value)
                            result.append(fst(tup))
                            mb = snd(tup)
                            if isNothing(mb):
                                return result
                            value = fromJust(mb)

                    return _g5

                return _g4

            return _g3

        return _g2

    return _g1
