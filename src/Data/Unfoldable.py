# pypurs: raw
def unfoldrArrayImpl(isNothing):
    def _g1(fromJust):
        def _g2(fst):
            def _g3(snd):
                def _g4(f):
                    def _g5(b):
                        result = []
                        value = b
                        while True:
                            mb = f(value)
                            if isNothing(mb):
                                return result
                            tup = fromJust(mb)
                            result.append(fst(tup))
                            value = snd(tup)

                    return _g5

                return _g4

            return _g3

        return _g2

    return _g1
