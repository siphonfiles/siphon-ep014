# ASR check (large-v3)

| line | result | differences (script → heard) | heard |
|---|---|---|---|
| a1 | CHECK 0.94 | fried → freed | FTX was run by Sam Bankman Freed. He also owned a trading firm called Alameda Research. |
| a2 | OK 1.00 |  | In public he said the two were kept apart. Alameda was a customer like any other. |
| a3 | CHECK 0.95 | fried → freed | In The Code It Wasn't, his co-founder Gary Wang, later testified that in 2019, Bankman Freed asked for a special setting. |
| a4 | OK 1.00 |  | It was called allow negative. It meant Alameda could keep withdrawing, even when its balance was below zero. |
| a5 | CHECK 0.91 | sixty five → 65; dollars → ∅ | Other big traders had credit lines in the millions. Alameda's, Wang testified, was raised step by step to about $65 billion. |
| a6 | OK 1.00 |  | And the money behind that credit line belonged to FTX's customers. |
| a7 | OK 1.00 |  | Customer cash often didn't even land at FTX. For years, deposits were sent to bank accounts controlled by Alameda. |
| a7b | OK 1.00 |  | One of those accounts belonged to a company called North Dimension. By the end of 2021, it had taken in at least a billion dollars of customer deposits. |
| a8 | OK 1.00 |  | Picture it simply, you send a thousand dollars to buy bitcoin, your screen shows the money, and the coin. |
| a9 | OK 1.00 |  | But the money itself is already somewhere else, working for a trading firm you never chose. |
| a10 | OK 1.00 |  | As long as only a few customers ask for their money at the same time, nobody sees the hole. |
| b1 | CHECK 0.95 | fried → freed | So what did Alameda do with it? At the trial, the people closest to Bankman Freed, laid it out. |
| b2 | CHECK 0.95 | point → ∅; dollars → ∅ | In 2021, he wanted the rival exchange Binance off his list of shareholders. The price was about $2.1 billion. |
| b3 | OK 1.00 |  | Caroline Ellison, who ran Alameda, testified that money borrowed from FTX helped pay for it. |
| b4 | CHECK 0.97 | dollar → ∅ | Then came the venture bets. In January 2022, he announced a $2 billion fund, FTX Ventures. |
| b5 | OK 1.00 |  | According to Ellison, that money came from Alameda too. |
| b6 | BAD 0.89 | five hundred → 500; dollars → ∅ | Some of those bets were wild. One was $500 million in a young artificial intelligence company called Anthropic. |
| b7 | BAD 0.79 | five hundred and forty six → 546; dollars → ∅ | Another was a stake in the trading app Robinhood. $546 million, borrowed from Alameda. |
| b8 | OK 1.00 |  | Then there was the money that went straight to the people at the top. |
| b9 | BAD 0.88 | fried → freed; dollars → ∅ | According to the bankruptcy filings, Alameda Lent Bankman freed $1 billion personally. |
| b10 | BAD 0.83 | point → ∅; five hundred and forty three → 543 | Another $2.3 billion went to a company he controlled. $543 million to his engineering chief, Nishad Singh. |
| b11 | BAD 0.83 | two hundred and forty → 240; dollars → ∅; thirty → 30 | In the Bahamas where FTX was based, the group spent more than $240 million on property. One penthouse alone cost $30 million. |
| b12 | OK 1.00 |  | and more than a hundred million went into American political donations, routed through so-called loans. Investigators found no sign they were ever repaid. |
| b13 | OK 1.00 |  | Then endorsement deals, and even a sports stadium. Nishad Singh testified that customer money went into all of it. |
| d1 | OK 1.00 |  | Then, in the spring of 2022, the crypto market crashed. |
| d2 | OK 1.00 |  | Lenders who had given Alameda billions wanted it back. All at once. |
| d2b | OK 1.00 |  | Crypto lenders like Genesis were calling in their loans. |
| d3 | CHECK 0.96 | fried → freed | Ellison testified that the only way to repay them was with FTX customers' money, and that Bankman Freed told her to do it. |
| d4 | BAD 0.79 | owed ftx → ode affects; point → ∅; dollars → ∅ | By that June, she said, Alameda Ode affects customers around $9.9 billion. |
| d5 | CHECK 0.96 | hole → whole | When one lender asked for a balance sheet, she prepared seven different versions. The one they sent made the whole far harder to see. |
| d6 | CHECK 0.98 | dollars → ∅ | According to the estate's investigators, by August 2022 the executives knew that more than $8 billion of customer cash was missing. |
| d6b | CHECK 0.93 | labelled → labeled; point → ∅; dollars → ∅ | In Alameda's records part of the hole sat in an account labeled as belonging to a Korean friend. The investigators called it a sham. It showed $8.9 billion. |
| d7 | OK 1.00 |  | They kept going. For three more months. |
| d8 | CHECK 0.95 | second → 2nd | On the 2nd of November, a news site published Alameda's balance sheet. Billions of it were in FTX's own token. |
| d9 | OK 1.00 |  | Four days later, Binance said it would sell all of its tokens. Customers ran for the door. |
| d9b | CHECK 0.93 | eighth → 8th | On the 8th, Binance agreed to buy FTX. The next day, it walked away. |
| d10 | CHECK 0.95 | dollars → ∅ | $6 billion left in three days. Then the door closed. |
| d11 | BAD 0.82 | the eleventh of → eleven | On 11 November, FTX filed for bankruptcy. Bankman, Fried resigned. |
| d12 | OK 1.00 |  | The man brought in to clean up was John Ray, who had once done the same job at Enron. He said he had never seen such a complete failure of corporate controls. |
| d12b | CHECK 0.94 | fried → freed | In December, Bankman Freed was arrested in the Bahamas and flown to New York to face charges. |
| d13 | CHECK 0.93 | fried → freed | A year later, a jury in New York convicted Bankman freed on all seven counts. |
| d14 | BAD 0.86 | twenty five → 25; dollars → ∅ | The judge gave him 25 years and ordered him to forfeit $11 billion. |
| e1 | BAD 0.85 | dollars → ∅; a hundred per cent → 100 | So now the second question. If $8 billion was gone, how did customers get more than 100% back? |
| e2 | OK 1.00 |  | Because most of it wasn't burned, it had been spent on things, and many of those things could be sold. |
| e3 | OK 1.00 |  | Ray's team went after every stake, every token, every property, and anyone who had been paid with customer money. |
| e4 | CHECK 0.91 | five hundred → 500; point → ∅ | The Anthropic shares were the most famous, bought for 500 million. Sold by the estate in 2024 for about 1.3 billion. |
| e4b | OK 1.00 |  | If the estate had kept them, they would be worth many times that today. But a bankruptcy pays debts. It doesn't hold on to bets. |
| e5 | BAD 0.84 | robinhood → robin hood | The Robin Hood shares were seized by the Justice Department. |
| e6 | BAD 0.86 | fourteen point → 14; sixteen point → 16; dollars → ∅ | In 2024, the estate said it expected to have between $14.5 and $16.3 billion to hand out. More than it owed. |
| e6b | OK 1.00 |  | Most of it came from selling what Alameda and FTX Ventures had bought, and from lawsuits. |
| e7 | OK 1.00 |  | Payments started in February 2025, then came the big round in May, and three more after it. |
| e8 | CHECK 0.97 | dollars → ∅ | As of the end of 2026, five rounds have paid out close to $11 billion. |
| e9 | BAD 0.68 | a hundred and five per cent → 105; a hundred and twenty → 120 | On paper, customers of the main exchange are now at 105%. Smaller accounts at 120%. |
| e10 | OK 1.00 |  | But there's a catch. Customers weren't paid back in crypto. They were paid in dollars. |
| e11 | CHECK 0.96 | ftx → for | And the court valued every coin at its price on the day for went bankrupt. That was close to the bottom of the market. |
| e12 | BAD 0.50 | sixteen thousand eight hundred and seventy one dollars → 16 871 | One Bitcoin was counted as $16,871. |
| e13 | BAD 0.74 | seventeen thousand seven hundred dollars → 17 700; twenty thousand → 20 000 | So a customer who had one Bitcoin got back about $17,700, or about $20,000, on a small account. |
| e14 | BAD 0.88 | fifty thousand → 50 000 | As we make this video, a Bitcoin is worth around 50,000, more than twice that. |
| e15 | BAD 0.84 | a hundred per cent → 100 | The paper says over 100%. For someone who held Bitcoin, it's less than half. |
| f1 | CHECK 0.95 | fried → freed | Bankman Freed has always argued that there was enough money all along. That FTX was short of cash, not broke. |
| f2 | OK 1.00 |  | The repayments, his lawyers say, prove it. |
| f3 | OK 1.00 |  | The courts disagree. The appeals court said customers were defrauded the moment their money was taken without their consent. Whether it came back later doesn't change that. |
| f4 | OK 1.00 |  | In June 2026, it upheld his conviction. He has now asked the Supreme Court to hear his case. |
| f4b | OK 1.00 |  | He has also asked for a presidential pardon. The White House has said there are no plans for one. |
| f5 | CHECK 0.93 | eighth → 8th | The justices are due to discuss it in private on the 8th of January, 2027. |
| f6 | OK 1.00 |  | The others have mostly moved on. Gary Wang and Nishad Singh cooperated, and were spared prison. |
| f6b | CHECK 0.95 | salame → salameh | Ryan Salameh, who ran FTX's business in the Bahamas and did not cooperate, got seven and a half years. |
| f7 | CHECK 0.92 | fourteen → 14 | Caroline Ellison served about 14 months and walked free in January 2026. |
| f8 | OK 1.00 |  | and the payments aren't finished. The trust says more are still to come. |
| f9 | OK 1.00 |  | So where did the $8 billion go? |
| f10 | OK 1.00 |  | Into a trading firm, a buyout, a fund, a stock, a penthouse, and a stack of loans to the people at the top. |
| f11 | OK 1.00 |  | Much of it was found and sold, but for the customers, it came back as something smaller than what they lost. |
| f12 | OK 1.00 |  | This is Siphon Files. Every claim in this video is sourced in the description. |
| t1 | CHECK 0.95 | eighth → 8th | On the 8th of November, 2022, the head of one of the world's biggest crypto exchanges sent his staff a short message. |
| t2 | BAD 0.87 | seventy two → 72; dollars → ∅ | In the last 72 hours, he wrote, customers had pulled out roughly $6 billion. |
| t3 | OK 1.00 |  | The rest of them never got the chance. Withdrawals stopped. Three days later FTX was bankrupt. |
| t4 | CHECK 0.92 | point → ∅; dollars → ∅ | Customers of its main exchange were short about $8.7 billion. |
| t5 | BAD 0.89 | hundred per cent → 100 | here's the strange part today most of those customers have been paid back more than a 100 |
| t5b | OK 1.00 |  | And yet many of them will tell you they lost most of what they had. |
| t6 | OK 1.00 |  | So where did the 8 billion actually go? And where did the money that came back come from? |

42 lines to look at

## Words heard with low confidence (p < 0.6)

| line | words |
|---|---|
| a2 | he@0.6s p0.60 |
| a3 | asked@6.0s p0.56 |
| a4 | allow@0.5s p0.26 |
| a5 | by@5.2s p0.59 |
| a6 | And@0.0s p0.54 |
| a8 | a@1.5s p0.40, bitcoin,@2.6s p0.46 |
| a9 | But@0.0s p0.44 |
| a10 | As@0.0s p0.58 |
| b9 | Lent@2.2s p0.60 |
| b10 | $2@0.3s p0.58 |
| b12 | and@0.0s p0.60 |
| b13 | Then@0.0s p0.32 |
| d5 | whole@5.4s p0.52 |
| d6b | part@1.0s p0.45, labeled@2.8s p0.44 |
| d7 | They@0.0s p0.58 |
| d8 | the@0.2s p0.41 |
| d11 | 11@0.2s p0.56, Bankman,@3.8s p0.59 |
| d12b | and@3.0s p0.55 |
| d13 | freed@2.9s p0.55 |
| d14 | and@1.7s p0.51 |
| e5 | Hood@0.4s p0.58 |
| e11 | And@0.0s p0.57, for@2.6s p0.29 |
| e12 | One@0.0s p0.59, Bitcoin@0.3s p0.50 |
| e13 | one@1.1s p0.60 |
| e15 | The@0.0s p0.48 |
| f5 | the@2.3s p0.26 |
| f6b | seven@5.1s p0.56 |
| f7 | and@2.3s p0.56 |
| f10 | Into@0.0s p0.29 |
| t1 | the@0.2s p0.50 |
| t5 | 100@4.5s p0.32 |
| t5b | And@0.0s p0.45 |
