class Twitter:

    def __init__(self):
        self.time = 0 # user_ids
        self.tweets = collections.defaultdict(list) # contains (-time, user_id, tweet_id)
        self.follows = collections.defaultdict(set) # adj list (followee : set(people they follow)
        

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.tweets[userId].append((self.time, tweetId))
        self.time -= 1

    def getNewsFeed(self, userId: int) -> List[int]:
        res = []
        min_heap = []

        friends = self.follows[userId] | {userId}

        for friend in friends:
            if friend not in self.tweets:
                continue
            idx = len(self.tweets[friend]) - 1
            time, tweet_id = self.tweets[friend][idx]
            min_heap.append((time, tweet_id, friend, idx))

        heapq.heapify(min_heap)

        while min_heap and len(res) < 10:
            time, tweet_id, followee_id, idx = heapq.heappop(min_heap)
            res.append(tweet_id)

            # if theres another tweet, lets find it
            if idx > 0:
                time, tweet_id = self.tweets[followee_id][idx - 1]
                heapq.heappush(min_heap, (time, tweet_id, followee_id, idx - 1))

        return res

        for i in range(len(self.tweets) - 1, -1, -1):
            if len(res) == 10:
                return res
            
            tweet_id, user_id = self.tweets[i]
            if user_id in self.follows.get(userId, []) or user_id == userId:
                res.append(tweet_id)
        
        return res
        
    def follow(self, followerId: int, followeeId: int) -> None:
        self.follows[followerId].add(followeeId)
        
    def unfollow(self, followerId: int, followeeId: int) -> None:
        if followeeId in self.follows[followerId]:
            self.follows[followerId].remove(followeeId)
        
