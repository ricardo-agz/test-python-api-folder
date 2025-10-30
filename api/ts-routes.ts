import { Request, Response } from 'express';

export default function handler(req: Request, res: Response) {
  res.send('<h1>Hello World!</h1>');
}
