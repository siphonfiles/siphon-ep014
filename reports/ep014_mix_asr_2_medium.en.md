# ASR check (medium.en)

| line | result | differences (script → heard) | heard |
|---|---|---|---|
| a1 | OK 1.00 |  | FTX was run by Sam Bankman-Fried. He also owned a trading firm called Alameda Research. |
| a2 | OK 1.00 |  | In public, he said the two were kept apart. Alameda was a customer like any other. |
| a3 | OK 1.00 |  | In the code it wasn't, his co-founder Gary Wang later testified that in 2019, Bankman-Fried asked for a special setting. |
| a4 | OK 1.00 |  | It was called allow negative. It meant Alameda could keep withdrawing, even when its balance was below zero. |
| a5 | CHECK 0.91 | sixty five → 65; dollars → ∅ | Other big traders had credit lines in the millions. Alameda's, Wang testified, was raised step by step to about $65 billion. |
| a6 | OK 1.00 |  | And the money behind that credit line belonged to FTX's customers. |
| a7 | OK 1.00 |  | Customer cash often didn't even land at FTX. For years, deposits were sent to bank accounts controlled by Alameda. |
| a7b | OK 1.00 |  | One of those accounts belonged to a company called North Dimension. By the end of 2021, it had taken in at least a billion dollars of customer deposits. |
| a8 | OK 1.00 |  | Picture it simply, you send a thousand dollars to buy Bitcoin, your screen shows the money and the coin. |
| a9 | OK 1.00 |  | But the money itself is already somewhere else, working for a trading firm you never chose. |
| a10 | OK 1.00 |  | As long as only a few customers ask for their money at the same time, nobody sees the hole. |
| b1 | OK 1.00 |  | So what did Alameda do with it? At the trial, the people closest to Bankman-Fried laid it out. |
| b2 | CHECK 0.95 | point → ∅; dollars → ∅ | In 2021, he wanted the rival exchange Binance off his list of shareholders. The price was about $2.1 billion. |
| b3 | OK 1.00 |  | Caroline Ellison, who ran Alameda, testified that money borrowed from FTX helped pay for it. |
| b4 | CHECK 0.97 | dollar → ∅ | Then came the venture bets. In January 2022, he announced a $2 billion fund, FTX Ventures. |
| b5 | OK 1.00 |  | According to Ellison, that money came from Alameda too. |
| b6 | BAD 0.89 | five hundred → 500; dollars → ∅ | Some of those bets were wild. One was $500 million in a young artificial intelligence company called Anthropic. |
| b7 | BAD 0.79 | five hundred and forty six → 546; dollars → ∅ | Another was a stake in the trading app Robinhood. $546 million, borrowed from Alameda. |
| b8 | OK 1.00 |  | Then there was the money that went straight to the people at the top. |
| b9 | OK 1.00 |  | According to the bankruptcy filings, Alameda lent Bankman-Fried one billion dollars personally. |
| b10 | BAD 0.83 | point → ∅; five hundred and forty three → 543 | Another 2.3 billion went to a company he controlled. 543 million to his engineering chief, Nishad Singh. |
| b11 | BAD 0.83 | two hundred and forty → 240; dollars → ∅; thirty → 30 | In the Bahamas where FTX was based, the group spent more than $240 million on property. One penthouse alone cost $30 million. |
| b12 | OK 1.00 |  | and more than a hundred million went into American political donations, routed through so-called loans. Investigators found no sign they were ever repaid. |
| b13 | OK 1.00 |  | then endorsement deals and even a sports stadium. Nishad Singh testified that customer money went into all of it. |
| d1 | OK 1.00 |  | Then, in the spring of 2022, the crypto market crashed. |
| d2 | OK 1.00 |  | Lenders who had given Alameda billions wanted it back. All at once. |
| d2b | OK 1.00 |  | Crypto lenders like Genesis were calling in their loans. |
| d3 | OK 1.00 |  | Ellison testified that the only way to repay them was with FTX customers' money, and that Bankman-Fried told her to do it. |
| d4 | BAD 0.86 | ftx → fx; point → ∅; dollars → ∅ | By that June, she said, Alameda owed FX customers around $9.9 billion. |
| d5 | CHECK 0.96 | hole → whole | When one lender asked for a balance sheet, she prepared seven different versions. The one they sent made the whole far harder to see. |
| d6 | CHECK 0.98 | dollars → ∅ | According to the estate's investigators, by August 2022, the executives knew that more than $8 billion of customer cash was missing. |
| d6b | CHECK 0.93 | labelled → labeled; point → ∅; dollars → ∅ | In Alameda's records, part of the hole sat in an account labeled as belonging to a Korean friend. The investigators called it a sham. It showed $8.9 billion. |
| d7 | OK 1.00 |  | They kept going for three more months. |
| d8 | CHECK 0.95 | second → 2nd | On the 2nd of November, a news site published Alameda's balance sheet. Billions of it were in FTX's own token. |
| d9 | OK 1.00 |  | Four days later, Binance said it would sell all of its tokens. Customers ran for the door. |
| d9b | CHECK 0.93 | eighth → 8th | On the 8th, Binance agreed to buy FTX. The next day, it walked away. |
| d10 | CHECK 0.95 | dollars → ∅ | $6 billion left in three days. Then the door closed. |
| d11 | CHECK 0.92 | eleventh → 11th | On the 11th of November, FTX filed for bankruptcy. Bankman. Fried resigned. |
| d12 | OK 1.00 |  | The man brought in to clean up was John Ray, who had once done the same job at Enron. He said he had never seen such a complete failure of corporate controls. |
| d12b | OK 1.00 |  | In December, Bankman Fried was arrested in the Bahamas and flown to New York to face charges. |
| d13 | OK 1.00 |  | A year later, a jury in New York convicted Bankman-Fried on all seven counts. |
| d14 | BAD 0.86 | twenty five → 25; dollars → ∅ | The judge gave him 25 years and ordered him to forfeit $11 billion. |
| e1 | BAD 0.85 | dollars → ∅; a hundred per cent → 100 | So now the second question, if $8 billion was gone, how did customers get more than 100% back? |
| e2 | OK 1.00 |  | Because most of it wasn't burned, it had been spent on things, and many of those things could be sold. |
| e3 | OK 1.00 |  | Ray's team went after every stake, every token, every property, and anyone who had been paid with customer money. |
| e4 | CHECK 0.91 | five hundred → 500; point → ∅ | The Anthropic shares were the most famous, bought for 500 million, sold by the estate in 2024 for about 1.3 billion. |
| e4b | CHECK 0.94 | on to → onto | If the estate had kept them, they would be worth many times that today. But a bankruptcy pays debts. It doesn't hold onto bets. |
| e5 | BAD 0.84 | robinhood → robin hood | The Robin Hood shares were seized by the Justice Department. |
| e6 | BAD 0.86 | fourteen point → 14; sixteen point → 16; dollars → ∅ | In 2024, the estate said it expected to have between $14.5 and $16.3 billion to hand out. More than it owed. |
| e6b | OK 1.00 |  | Most of it came from selling what Alameda and FTX Ventures had bought, and from lawsuits. |
| e7 | OK 1.00 |  | Payments started in February 2025. Then came the big round in May and three more after it. |
| e8 | CHECK 0.97 | dollars → ∅ | As of the end of 2026, five rounds have paid out close to $11 billion. |
| e9 | BAD 0.68 | a hundred and five per cent → 105; a hundred and twenty → 120 | On paper, customers of the main exchange are now at 105%, smaller accounts at 120. |
| e10 | OK 1.00 |  | But there's a catch. Customers weren't paid back in crypto. They were paid in dollars. |
| e11 | CHECK 0.96 | ftx → for | and the court valued every coin at its price on the day for went bankrupt. That was close to the bottom of the market. |
| e12 | BAD 0.50 | sixteen thousand eight hundred and seventy one dollars → 16 871 | 1 Bitcoin was counted as $16,871. |
| e13 | BAD 0.74 | seventeen thousand seven hundred dollars → 17 700; twenty thousand → 20 000 | So a customer who had one Bitcoin got back about $17,700 or about $20,000 on a small account. |
| e14 | BAD 0.88 | fifty thousand → 50 000 | As we make this video, a Bitcoin is worth around 50,000, more than twice that. |
| e15 | BAD 0.84 | a hundred per cent → 100 | The paper says over 100%. For someone who held Bitcoin, it's less than half. |
| f1 | OK 1.00 |  | Bankman-Fried has always argued that there was enough money all along, that FTX was short of cash, not broke. |
| f2 | OK 1.00 |  | The repayments, his lawyers say, prove it. |
| f3 | OK 1.00 |  | The courts disagree. The appeals court said customers were defrauded the moment their money was taken without their consent. Whether it came back later doesn't change that. |
| f4 | OK 1.00 |  | In June 2026, it upheld his conviction. He has now asked the Supreme Court to hear his case. |
| f4b | OK 1.00 |  | He has also asked for a presidential pardon. The White House has said there are no plans for one. |
| f5 | BAD 0.86 | the eighth of → eight | The justices are due to discuss it in private on 8 January 2027. |
| f6 | OK 1.00 |  | The others have mostly moved on. Gary Wang and Nishad Singh cooperated and were spared prison. |
| f6b | CHECK 0.95 | salame → salome | Ryan Salome, who ran FTX's business in the Bahamas and did not cooperate, got seven and a half years. |
| f7 | CHECK 0.92 | fourteen → 14 | Caroline Ellison served about 14 months and walked free in January 2026. |
| f8 | OK 1.00 |  | and the payments aren't finished. The trust says more are still to come. |
| f9 | OK 1.00 |  | So where did the 8 billion go? |
| f10 | OK 1.00 |  | into a trading firm, a buyout, a fund, a stock, a penthouse and a stack of loans to the people at the top. |
| f11 | OK 1.00 |  | Much of it was found and sold, but for the customers, it came back as something smaller than what they lost. |
| f12 | OK 1.00 |  | This is Siphon Files. Every claim in this video is sourced in the description. |
| t1 | CHECK 0.95 | eighth → 8th | On the 8th of November 2022, the head of one of the world's biggest crypto exchanges sent his staff a short message. |
| t2 | BAD 0.87 | seventy two → 72; dollars → ∅ | In the last 72 hours, he wrote, customers had pulled out roughly $6 billion. |
| t3 | OK 1.00 |  | The rest of them never got the chance. Withdrawals stopped. Three days later, FTX was bankrupt. |
| t4 | CHECK 0.92 | point → ∅; dollars → ∅ | Customers of its main exchange were short about $8.7 billion. |
| t5 | BAD 0.86 | a hundred per cent → 100 | Here's the strange part. Today, most of those customers have been paid back more than 100%. |
| t5b | OK 1.00 |  | and yet many of them will tell you they lost most of what they had. |
| t6 | OK 1.00 |  | So where did the 8 billion actually go? And where did the money that came back come from? |

35 lines to look at

## Words heard with low confidence (p < 0.6)

| line | words |
|---|---|
| a8 | Bitcoin,@2.7s p0.51 |
| b1 | laid@4.7s p0.57 |
| b9 | one@3.3s p0.24 |
| d2b | Crypto@0.0s p0.57 |
| d4 | FX@2.3s p0.37 |
| d7 | for@0.9s p0.57 |
| d8 | the@0.3s p0.51 |
| d11 | the@0.3s p0.37, Fried@5.0s p0.49 |
| d12b | Fried@1.6s p0.56 |
| e2 | Because@0.0s p0.43 |
| e4b | onto@6.6s p0.43 |
| e7 | and@4.4s p0.57 |
| e11 | for@2.8s p0.58 |
| e12 | 1@0.0s p0.44, Bitcoin@0.4s p0.57 |
| e13 | one@1.2s p0.42, Bitcoin@1.4s p0.57, or@4.2s p0.46 |
| f6b | seven@5.2s p0.57 |
| f10 | and@4.4s p0.59 |
| t1 | 2022,@1.2s p0.59 |
| t5b | and@0.0s p0.50 |
