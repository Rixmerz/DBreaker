CREATE OR ALTER PROCEDURE dbo.usp_trasladar_stock
  @origen int, @destino int, @producto int, @cantidad int, @saldo_origen int OUTPUT
AS
BEGIN
  SET NOCOUNT ON;
  DECLARE @disp int, @ocupado int, @max int, @urg varchar(1);
  IF @cantidad IS NULL OR @cantidad <= 0
    THROW 50001, 'Cantidad invalida', 1;
  IF @origen = @destino
    THROW 50002, 'Origen igual a destino', 1;
  SELECT @disp = cantidad FROM dbo.stock WHERE bodega = @origen AND producto = @producto;
  IF @disp IS NULL OR @disp < @cantidad
    THROW 50003, 'Stock insuficiente en origen', 1;
  SELECT @max = max_unidades FROM dbo.capacidades WHERE bodega = @destino;
  IF @max IS NULL
    THROW 50004, 'Bodega destino no existe', 1;
  SELECT @ocupado = ISNULL(SUM(cantidad), 0) FROM dbo.stock WHERE bodega = @destino;
  IF @ocupado + @cantidad > @max
    THROW 50005, 'Capacidad de destino excedida', 1;
  SET @urg = CASE WHEN @cantidad >= 100 THEN 'S' ELSE 'N' END;
  BEGIN TRANSACTION;
  UPDATE dbo.stock SET cantidad = cantidad - @cantidad WHERE bodega = @origen AND producto = @producto;
  UPDATE dbo.stock SET cantidad = cantidad + @cantidad WHERE bodega = @destino AND producto = @producto;
  IF @@ROWCOUNT = 0
    INSERT INTO dbo.stock (bodega, producto, cantidad) VALUES (@destino, @producto, @cantidad);
  INSERT INTO dbo.traslados (id, origen, destino, producto, cantidad, urgente)
  VALUES (NEXT VALUE FOR dbo.seq_traslados, @origen, @destino, @producto, @cantidad, @urg);
  COMMIT TRANSACTION;
  SELECT @saldo_origen = cantidad FROM dbo.stock WHERE bodega = @origen AND producto = @producto;
END
