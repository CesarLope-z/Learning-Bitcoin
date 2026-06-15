# Day 3 Morning Lab: Lightning in Practice and on Regtest

This lab has two parts.

1. Use real mobile Lightning wallets with very small amounts.
2. Use a local Polar regtest network to inspect channels, invoices, routing,
  liquidity, and closing behavior without real funds.

The goal is not just to make a payment. The goal is to explain what changed in
the network when the payment succeeded or failed.

## Learning Goals

By the end of this lab, you should be able to:

- Receive and send a Lightning payment with a mobile wallet.
- Identify when a wallet is self-custodial or custodial.
- Explain why a Lightning payment may include routing fees, liquidity fees, or
on-chain fees.
- Explain what a Lightning invoice is used for.
- Open local regtest Lightning channels in Polar.
- Pay a multi-hop invoice across `Alice -> Bob -> Carol`.
- Inspect how channel balances change after a routed payment.
- Explain why a route can exist but still fail.

## Safety Notes for the Mobile Wallet Part

The first part uses real Lightning wallets and may use real bitcoin.

- Use only small amounts provided for this exercise.
- Do not use personal savings or meaningful funds.
- Do not share your wallet seed phrase or recovery words.
- Do not post invoices, screenshots, or transaction details publicly.
- Fees are real. If a wallet opens or adjusts liquidity, some fees may not be
recoverable.
- If you are uncomfortable installing a wallet or receiving real funds, pair
with another student and complete the observation questions together.

## Materials

- A phone with internet access.
- Phoenix Wallet installed from the official app store:
  - iOS: App Store listing linked from [https://phoenix.acinq.co/](https://phoenix.acinq.co/)
  - Android: Google Play or APK release linked from [https://phoenix.acinq.co/](https://phoenix.acinq.co/)
- A second Lightning wallet for your neighbor; custodial wallets are acceptable
for this exercise.
- Docker Desktop or Docker Engine running on your laptop.
- Polar Lightning installed on your laptop.

Phoenix describes itself as a self-custodial Bitcoin wallet for
Lightning payments in its official README:
[https://github.com/ACINQ/phoenix](https://github.com/ACINQ/phoenix)

---

# Part 1: Mobile Lightning Wallet in Practice

## Task 1: Install and Prepare Phoenix

1. Install Phoenix Wallet on your phone.
2. Create a new wallet. The wallet creation process creates a recovery phrase
  in the app; later at home, you should write it down and keep this recovery
   phrase secret. You could lose funds if you lose your recovery phrase.
3. Find the screen for receiving a Lightning payment.
4. Create a Lightning invoice (BOLT 11) for the small amount announced in class.
5. Copy that invoice string, starting with `lnbc`, to your clipboard.
6. Submit or show that invoice for payment during the class demonstration.
7. Paste the Lightning invoice string into the field of [https://lightningdecoder.com](https://lightningdecoder.com) to break down the different parts of the invoice.

Based on that information, answer the following questions:

```text
- What is the invoice amount?

- What is the invoice expiry time?

- Does the invoice begin with lnbc...?

- Does the invoice include any information about which fees will be charged? What such information is exactly provided and what does it mean?
```

## Task 2: Receive a Class Payment

During the class demonstration, a small Lightning payment will be sent to
participating Phoenix wallets.

When your invoice is paid, record:

```text
Amount requested:
Amount received:
Total fees shown by Phoenix, if any:
Fee labels used by Phoenix:
Approximate time until payment completed:
Any message about liquidity, channel creation, splice, or on-chain fees:
```

Discussion questions:

1. Did you receive exactly the invoice amount, or did the wallet show a fee?
2. If a fee appeared, was it a routing fee, liquidity fee, mining fee, service
  fee, or something else?
3. Did Phoenix need to make your wallet able to receive Lightning payments?
4. Did this feel like an on-chain Bitcoin transaction? Why or why not?
5. What does "self-custodial" mean for this wallet?

## Task 3: Send Funds to a Neighbor

Pair with a neighbor.

Your neighbor should prepare to use another Lightning wallet. It may be:

- another self-custodial wallet, or
- a custodial Lightning wallet (such as Blink wallet).

The neighbor creates a Lightning invoice worth half of the amount that you
received in Task 2. Then use Phoenix to send the funds to that invoice.

Record:

```text
Neighbor wallet name:
Is the neighbor wallet self-custodial or custodial?
Invoice amount:
Fee shown before sending:
Final status: succeeded / failed / pending:
Time until payment completed:
```

If the payment fails, do not immediately retry. First write down:

```text
Error message:
Was the invoice expired?
Was the amount too large?
Did Phoenix report routing or liquidity problems?
Did the receiving wallet require a minimum amount?
```

## Task 4: Explain the Network-Level Path

Answer these questions with your partner.

1. Who created the invoice?
2. Who knew the payment hash?
3. Who revealed the preimage when the payment completed?
4. Did your phone broadcast an on-chain Bitcoin transaction?
5. If your neighbor used a custodial wallet, what was different?

---

# Part 2: Local Polar Lightning Demo

This part uses regtest bitcoin. The funds are not real.

Use Polar as the lab bench. Polar runs its own Docker containers for Bitcoin
Core regtest and the Lightning nodes, and it provides the UI, logs, terminals,
and node connection information. Your job is to explain the protocol state
transitions.

This Polar section does not use the workshop Docker container or the
`lnd` binary installed inside that container. The workshop container is not
required for this part.

## Polar Setup Check

1. Install Docker Desktop or Docker Engine on your laptop.
2. Start Docker Desktop or Docker Engine.
3. Install and open Polar.
4. In a normal terminal on your laptop, not inside the workshop container, check
  that Docker is available:

```bash
docker --version
docker ps
```

At this point, `docker ps` may show no running containers. That is fine.

After starting the Polar network later in this lab, run:

```bash
docker ps
```

You should then see Polar-created containers for the regtest Bitcoin node and
the Lightning nodes.

If the workshop container happens to be running, it can remain running. Polar
does not need to connect to it.

## Target Topology

Create this network:

```text
Alice  <---- channel ---->  Bob  <---- channel ---->  Carol
payer                     router                  merchant
```

Recommended node roles:

- Alice: payer
- Bob: routing node
- Carol: merchant/payee

Recommended first run:

- One Bitcoin Core regtest node.
- Three LND nodes: Alice, Bob, Carol.
- Alice funds the Alice-Bob channel.
- Bob funds the Bob-Carol channel.

This setup gives the payment the correct liquidity direction for:

```text
Alice pays Carol through Bob.
```

## Task 5: Start the Polar Network

1. Start Docker Desktop or Docker Engine.
2. Open Polar.
3. Create a new network.
4. Add one Bitcoin Core backend.
5. Add three LND nodes named:
  - `Alice`
  - `Bob`
  - `Carol`
6. Start the network.
7. Wait until all nodes are running.

Record:

```text
Bitcoin backend:
Lightning implementation:
Alice node status:
Bob node status:
Carol node status:
```

## Task 6: Fund Alice and Bob

Use Polar's funding controls to give regtest bitcoin to Alice and Bob.

Recommended:

```text
Alice: enough funds to open a 100,000 sat channel
Bob: enough funds to open a 100,000 sat channel
Carol: no funds required for the first payment
```

Mine blocks if Polar asks you to confirm wallet funds.

Record:

```text
Alice on-chain balance:
Bob on-chain balance:
Carol on-chain balance:
Current block height:
```

Protocol question:

```text
Why does Carol not need on-chain funds to receive the first Lightning payment?
```

## Task 7: Open Two Channels

Open these channels:

```text
Alice -> Bob:   100,000 sats capacity
Bob   -> Carol: 100,000 sats capacity
```

Important: Bob should fund the Bob-Carol channel. This gives Bob outgoing
liquidity toward Carol.

Mine enough blocks for the channels to confirm.

Before making a payment, record the channel balances.

```text
Alice-Bob channel
Capacity:
Alice local balance:
Bob local balance:

Bob-Carol channel
Capacity:
Bob local balance:
Carol local balance:
```

Optional LND terminal checks:

Open each node's terminal in Polar and run:

```bash
lncli channelbalance
lncli listchannels
```

## Task 8: Carol Creates an Invoice

On Carol's node, create an invoice:

```text
Amount: 10,000 sats
Memo: Day 3 routed payment
```

Record:

```text
Invoice amount:
Invoice memo:
Payment hash:
Invoice expiry:
Invoice string starts with:
```

Optional LND terminal command on Carol:

```bash
lncli addinvoice --amt 10000 --memo "Day 3 routed payment"
```

## Task 9: Alice Pays Carol Through Bob

Use Alice to pay Carol's invoice.

Before clicking send, check whether the payment preview shows a fee.

Record:

```text
Invoice amount:
Fee shown to Alice:
Payment status:
Route used:
Did Bob appear as an intermediate hop?
```

Optional LND terminal command on Alice:

```bash
lncli payinvoice <PASTE_CAROL_INVOICE_HERE>
```

After payment succeeds, inspect the two channels again.

```text
Alice-Bob channel after payment
Capacity:
Alice local balance:
Bob local balance:

Bob-Carol channel after payment
Capacity:
Bob local balance:
Carol local balance:
```

## Task 10: Explain the Balance Changes

Complete this table.


| Channel   | Before | After | What changed? |
| --------- | ------ | ----- | ------------- |
| Alice-Bob |        |       |               |
| Bob-Carol |        |       |               |


Questions:

1. Did either channel capacity change?
2. Which side lost local balance on the Alice-Bob channel?
3. Which side gained local balance on the Alice-Bob channel?
4. Which side lost local balance on the Bob-Carol channel?
5. Which side gained local balance on the Bob-Carol channel?
6. Did Bob take custody of Carol's final payment?
7. How could Bob earn a fee while still forwarding atomically?

Expected concept:

```text
Channel capacity stays fixed.
Liquidity moves from one side of each channel to the other.
Bob's balances change on both channels.
Bob can earn a routing fee without becoming the final custodian of Carol's funds.
```

## Task 11: Make a Route Fail

Try at least one failure case.

Suggested failure cases:

1. Carol creates an invoice larger than Bob's available outgoing liquidity on
  the Bob-Carol channel.
2. Carol tries to pay Alice before Carol has enough outgoing liquidity.
3. Stop Bob's node and try to pay through Bob.
4. Use an expired invoice.

Record:

```text
Failure case tried:
Expected reason for failure:
Actual error message:
What this teaches about Lightning:
```

Key lesson:

```text
A route can exist as a graph path but still fail because liquidity is on the
wrong side of a channel, a node is offline, the invoice is invalid, or the
payment policy cannot be satisfied.
```

## Task 12: Close a Channel

Choose one channel and cooperatively close it.

Then inspect:

```text
Was an on-chain transaction created?
Which channel closed?
What balances were paid out?
Did the channel disappear from the active channel list?
```

If time permits, mine a block and inspect the Bitcoin Core regtest view in
Polar.

Conceptual question:

```text
When did Bitcoin settlement happen: during the Lightning payment, or during the
channel close?
```

---

# Final Lab Questions

1. Where was the bitcoin during the routed payment?
2. What did the invoice commit Alice to pay?
3. What does the payment preimage prove?
4. Why did Bob need outgoing liquidity toward Carol?
5. Why can graph connectivity be insufficient for a successful route?
6. What was different between the Phoenix mobile-wallet payment and the Polar
  regtest payment?
7. What was different between paying a self-custodial wallet and a custodial
  wallet?

