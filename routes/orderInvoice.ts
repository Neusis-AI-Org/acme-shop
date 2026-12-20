/*
 * Copyright (c) 2014-2026 Bjoern Kimminich & the OWASP Juice Shop contributors.
 * SPDX-License-Identifier: MIT
 */

import { type Request, type Response, type NextFunction } from 'express'

import { ordersCollection } from '../data/mongodb'
import * as security from '../lib/insecurity'

// SHOP-1241: a customer downloads the PDF invoice of an order from their order history.
export function orderInvoice () {
  return async (req: Request, res: Response, next: NextFunction) => {
    const loggedInUser = security.authenticatedUsers.get(req.headers?.authorization?.replace('Bearer ', ''))
    if (!loggedInUser?.data?.id) {
      next(new Error('Blocked illegal activity by ' + req.socket.remoteAddress))
      return
    }
    const order = await ordersCollection.findOne({ orderId: req.params.id })
    if (!order) {
      res.status(404).json({ status: 'error', data: 'No such order' })
      return
    }
    // Orders store the customer's email masked, as orderHistory reads it.
    if (!loggedInUser.data.email || order.email !== loggedInUser.data.email.replace(/[aeiou]/gi, '*')) {
      res.status(403).json({ status: 'error', data: 'Not your order' })
      return
    }

    const mupdf = await import('mupdf')
    const doc = new mupdf.PDFDocument()
    const font = doc.addSimpleFont(new mupdf.Font('Helvetica'))
    const resources = doc.addObject({ Font: { F1: font } })
    const lines = [
      `Acme Shop - invoice ${order.orderId}`,
      `Customer: ${order.email}`,
      '',
      ...order.products.map((p: { quantity: number, name: string, total: number }) => `${p.quantity} x ${p.name}   ${p.total.toFixed(2)}`),
      '',
      `Total: ${order.totalPrice.toFixed(2)}`
    ]
    const text = lines.map(l => `(${l.replace(/[()\\]/g, '\\$&')}) '`).join(' ')
    const page = doc.addPage([0, 0, 595, 842], 0, resources, `BT /F1 12 Tf 50 800 Td 16 TL ${text} ET`)
    doc.insertPage(-1, page)
    const pdf = doc.saveToBuffer('compress').asUint8Array()

    res.setHeader('Content-Disposition', `attachment; filename="invoice-${order.orderId}.pdf"`)
    res.type('application/pdf').send(Buffer.from(pdf))
  }
}
